import { Chess } from "chess.js";
const STANDARD_START_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1";
const NAG_MAP = {
    1: "!",
    2: "?",
    3: "!!",
    4: "??",
    5: "!?",
    6: "?!",
    7: "[]",
    10: "=",
    13: "~",
    14: "+=",
    15: "=+",
    16: "+/-",
    17: "-/+",
    18: "+-",
    19: "-+",
    22: "zz",
};
export function parseCommentDirectives(rawComment) {
    const csl = [];
    const cal = [];
    let cleaned = rawComment.replace(/\[%csl\s+([^\]]+)\]/gi, (_, list) => {
        for (const item of list.split(",")) {
            const trimmed = item.trim();
            const match = trimmed.match(/^([GRYB])([a-h][1-8])$/i);
            if (match) {
                csl.push({
                    color: match[1].toUpperCase(),
                    square: match[2].toLowerCase(),
                });
            }
        }
        return "";
    });
    cleaned = cleaned.replace(/\[%cal\s+([^\]]+)\]/gi, (_, list) => {
        for (const item of list.split(",")) {
            const trimmed = item.trim();
            const match = trimmed.match(/^([GRYB])([a-h][1-8])([a-h][1-8])$/i);
            if (match) {
                cal.push({
                    color: match[1].toUpperCase(),
                    from: match[2].toLowerCase(),
                    to: match[3].toLowerCase(),
                });
            }
        }
        return "";
    });
    cleaned = cleaned.replace(/\[%[^\]]*\]/g, "").replace(/\s+\n/g, "\n").trim();
    return { text: cleaned, csl, cal };
}
function splitPgnGames(pgnContent) {
    const lines = pgnContent.replace(/\r\n/g, "\n").split("\n");
    const games = [];
    let current = [];
    let seenMoves = false;
    for (const line of lines) {
        const trimmed = line.trim();
        if (trimmed.startsWith("[") && trimmed.endsWith("]") && seenMoves) {
            games.push(current.join("\n").trim());
            current = [line];
            seenMoves = false;
        }
        else {
            current.push(line);
            if (trimmed && !trimmed.startsWith("[")) {
                seenMoves = true;
            }
        }
    }
    if (current.length > 0 && current.some((l) => l.trim().length > 0)) {
        games.push(current.join("\n").trim());
    }
    return games;
}
function tokenizeMoveText(moveText) {
    const tokens = [];
    let i = 0;
    const n = moveText.length;
    while (i < n) {
        const ch = moveText[i];
        if (/\s/.test(ch)) {
            i++;
            continue;
        }
        if (ch === "{") {
            const end = moveText.indexOf("}", i + 1);
            if (end === -1) {
                tokens.push({ type: "COMMENT", value: moveText.slice(i + 1) });
                break;
            }
            tokens.push({ type: "COMMENT", value: moveText.slice(i + 1, end) });
            i = end + 1;
            continue;
        }
        if (ch === ";") {
            const end = moveText.indexOf("\n", i + 1);
            i = end === -1 ? n : end + 1;
            continue;
        }
        if (ch === "(") {
            tokens.push({ type: "LPAREN" });
            i++;
            continue;
        }
        if (ch === ")") {
            tokens.push({ type: "RPAREN" });
            i++;
            continue;
        }
        if (ch === "$") {
            let j = i + 1;
            while (j < n && /\d/.test(moveText[j]))
                j++;
            const code = parseInt(moveText.slice(i + 1, j), 10);
            tokens.push({ type: "NAG", value: NAG_MAP[code] || `$${code}` });
            i = j;
            continue;
        }
        // Read word token
        let j = i;
        while (j < n && !/[\s{}()]/.test(moveText[j])) {
            j++;
        }
        const word = moveText.slice(i, j);
        i = j;
        if (word === "1-0" ||
            word === "0-1" ||
            word === "1/2-1/2" ||
            word === "*" ||
            word === "½-½") {
            tokens.push({ type: "RESULT", value: word });
        }
        else if (/^\d+\.+$/.test(word)) {
            tokens.push({ type: "MOVE_NUM" });
        }
        else {
            // Handle compact "1.e4" or "1...e5" or "2.Nf3!"
            const compactMatch = word.match(/^(\d+\.+)(.+)$/);
            const rawSan = compactMatch ? compactMatch[2] : word;
            if (rawSan && !/^\.+$/.test(rawSan)) {
                // Strip inline glyph suffixes like "!" "?" "!!" "??" "!?" "?!"
                const glyphMatch = rawSan.match(/^(.+?)([!?]{1,2})$/);
                if (glyphMatch && /[a-h1-8O#+=NBRQK]/i.test(glyphMatch[1])) {
                    tokens.push({ type: "SYMBOL", value: glyphMatch[1] });
                    tokens.push({ type: "NAG", value: glyphMatch[2] });
                }
                else {
                    tokens.push({ type: "SYMBOL", value: rawSan });
                }
            }
        }
    }
    return tokens;
}
function normalizeSan(san) {
    // Handle zero castling O-O / 0-0
    return san.replace(/^0-0-0/, "O-O-O").replace(/^0-0/, "O-O");
}
function parseTokenSequence(tokens, startIndex, initialFen, idPrefix, startPly) {
    const chess = new Chess(initialFen);
    const moves = [];
    let idx = startIndex;
    let ply = startPly;
    while (idx < tokens.length) {
        const tok = tokens[idx];
        if (tok.type === "RPAREN") {
            return { moves, nextIndex: idx + 1 };
        }
        if (tok.type === "RESULT") {
            idx++;
            continue;
        }
        if (tok.type === "MOVE_NUM") {
            idx++;
            continue;
        }
        if (tok.type === "COMMENT") {
            if (moves.length > 0) {
                const last = moves[moves.length - 1];
                const parsed = parseCommentDirectives(tok.value);
                if (parsed.text) {
                    last.comment = last.comment
                        ? `${last.comment}\n${parsed.text}`
                        : parsed.text;
                }
                last.csl.push(...parsed.csl);
                last.cal.push(...parsed.cal);
            }
            idx++;
            continue;
        }
        if (tok.type === "NAG") {
            if (moves.length > 0) {
                moves[moves.length - 1].nags.push(tok.value);
            }
            idx++;
            continue;
        }
        if (tok.type === "LPAREN") {
            if (moves.length > 0) {
                const targetMove = moves[moves.length - 1];
                const varId = `${targetMove.id}-v${targetMove.alternatives.length}`;
                const sub = parseTokenSequence(tokens, idx + 1, targetMove.fenBefore, varId, targetMove.ply);
                if (sub.moves.length > 0) {
                    targetMove.alternatives.push(sub.moves);
                }
                idx = sub.nextIndex;
            }
            else {
                // Variation right before any move inside a branch -> consume defensively
                const sub = parseTokenSequence(tokens, idx + 1, chess.fen(), `${idPrefix}-x`, ply);
                idx = sub.nextIndex;
            }
            continue;
        }
        if (tok.type === "SYMBOL") {
            const fenBefore = chess.fen();
            const turn = chess.turn();
            const moveNumMatch = fenBefore.match(/\s(\d+)$/);
            const moveNumber = moveNumMatch ? parseInt(moveNumMatch[1], 10) : 1;
            const candidate = normalizeSan(tok.value);
            try {
                const moveObj = chess.move(candidate);
                if (moveObj) {
                    const fenAfter = chess.fen();
                    const uci = `${moveObj.from}${moveObj.to}${moveObj.promotion ?? ""}`;
                    moves.push({
                        id: `${idPrefix}-${ply}`,
                        ply,
                        moveNumber,
                        turn,
                        san: moveObj.san,
                        uci,
                        from: moveObj.from,
                        to: moveObj.to,
                        fenBefore,
                        fenAfter,
                        comment: "",
                        nags: [],
                        csl: [],
                        cal: [],
                        alternatives: [],
                    });
                    ply++;
                }
            }
            catch {
                // Fallback: ignore stray/non-move symbols gracefully
            }
            idx++;
        }
    }
    return { moves, nextIndex: idx };
}
function normalizeFenTurnAndCounters(fen) {
    const parts = fen.trim().split(/\s+/);
    if (parts.length === 4) {
        return `${parts.join(" ")} 0 1`;
    }
    return fen.trim();
}
export function extractAcceptedLines(moves) {
    if (moves.length === 0)
        return [];
    const mainLine = moves.map((m) => m.san);
    const lines = [mainLine];
    // If the very first move has alternatives (e.g. multiple winning author continuations)
    if (moves[0].alternatives.length > 0) {
        for (const alt of moves[0].alternatives) {
            if (alt.length > 0) {
                lines.push(alt.map((m) => m.san));
            }
        }
    }
    return lines;
}
export function parsePgnDatabase(pgnContent, idPrefix = "g") {
    const rawGames = splitPgnGames(pgnContent);
    const results = [];
    for (let gi = 0; gi < rawGames.length; gi++) {
        const raw = rawGames[gi];
        const headers = {};
        const bodyLines = [];
        for (const line of raw.split("\n")) {
            const m = line.trim().match(/^\[([A-Za-z0-9_]+)\s+"(.*)"\]$/);
            if (m) {
                headers[m[1]] = m[2];
            }
            else {
                bodyLines.push(line);
            }
        }
        const rawFen = headers.FEN ? normalizeFenTurnAndCounters(headers.FEN) : STANDARD_START_FEN;
        let validFen = STANDARD_START_FEN;
        try {
            const probe = new Chess(rawFen);
            validFen = probe.fen();
        }
        catch {
            validFen = STANDARD_START_FEN;
        }
        const moveText = bodyLines.join("\n").trim();
        const tokens = tokenizeMoveText(moveText);
        // Check leading root comment(s) before first move
        let tokOffset = 0;
        let initialComment = "";
        const initialCsl = [];
        const initialCal = [];
        while (tokOffset < tokens.length && tokens[tokOffset].type === "COMMENT") {
            const parsed = parseCommentDirectives(tokens[tokOffset].value);
            if (parsed.text) {
                initialComment = initialComment
                    ? `${initialComment}\n\n${parsed.text}`
                    : parsed.text;
            }
            initialCsl.push(...parsed.csl);
            initialCal.push(...parsed.cal);
            tokOffset++;
        }
        const { moves } = parseTokenSequence(tokens, tokOffset, validFen, `${idPrefix}-${gi}`, 1);
        const sideMatch = validFen.split(/\s+/)[1];
        const sideToMove = sideMatch === "b" ? "b" : "w";
        results.push({
            id: `${idPrefix}-${gi}`,
            index: gi + 1,
            event: headers.Event || `Game ${gi + 1}`,
            site: headers.Site || "",
            date: headers.Date || "",
            round: headers.Round || String(gi + 1),
            white: headers.White || "White",
            black: headers.Black || "Black",
            result: headers.Result || "*",
            eco: headers.ECO,
            opening: headers.Opening,
            section: headers.Section || "Study",
            topic: headers.Topic || "",
            initialFen: validFen,
            sideToMove,
            initialComment,
            initialCsl,
            initialCal,
            moves,
            points: 1,
            stars: "1",
            acceptedLines: extractAcceptedLines(moves),
        });
    }
    return results;
}
