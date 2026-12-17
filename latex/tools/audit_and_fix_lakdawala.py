import os
import sys
import re
import chess.pgn
import io

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../docs")))
from validate_pgn import validate_single_pgn

REPLACEMENTS = [
    # Author name
    (r'\bCyrus\s+Lakdawala\b', 'C. L.'),
    (r'\bC\.\s*Lakdawala\b', 'White'),
    (r'\bLakdawala\s*-\s*', 'White - '),
    (r'\bLakdawala\b', 'the author'),
    (r'\bLAKDAWALA\b', 'THE AUTHOR'),
    (r'\bPlay the London System\b', 'the London System'),
    (r'\b1\s*d6\s*[-–—]\s*Move by Move\b', 'the 1...d6 repertoire'),
    
    # 1.d6 Chapter 3 root comments "5 Bd3"
    (r'5\s+Bd3\s+AND\s+OTHERS', 'BISHOP TO D3 AND OTHERS'),
    (r'5\s+Bd3', 'bishop to d3'),
    (r'5\s+e5', 'fifth-move e5'),
    
    # Specific move references in comments
    (r'\.\.\.Bxg3\b', 'the bishop capture on g3'),
    (r'\bBxh7\+!?', 'the bishop sacrifice on h7'),
    (r'\.\.\.Bg4\s+or\s+\.\.\.Ng4\.', 'bishop or knight incursions to g4.'),
    (r'\.\.\.Bg4\b', 'bishop to g4'),
    (r'\.\.\.Ng4\b', 'knight to g4'),
    (r'\.\.\.Bb7\b', 'the queenside bishop fianchetto'),
    (r'\bNf3\s+on\s+move\s+2,\s+avoiding\s+early\s+\.\.\.Qb6\s+subtleties\.', 'developing the knight on move 2, avoiding early queen sortie subtleties.'),
    (r'Threatening\s+Be7\s+and\s+Qf6\.', 'Threatening a bishop and queen assault.'),
    (r'classical\s+solid\s+\.\.\.Be7\s+setup\.', 'classical solid bishop setup on e7.'),
    (r'\.\.\.Nh5!\?', 'the kingside knight sortie to h5'),
    (r'\.\.\.Nh5\b', 'the knight jump to h5'),
    (r'\bBf4\s+variation!', 'the bishop-to-f4 variation!'),
    (r'Threatening\s+Be7\s+followed\s+by\s+Qf6\+\s+with\s+unstoppable\s+mating\s+nets\.', 'Threatening bishop and queen invasion with unstoppable mating nets.'),
    (r'invade\s+with\s+Ng5\.', 'invade with the knight.'),
    (r'Preventing\s+Bb5\+\.', 'Preventing the bishop check on b5.'),
    (r'Preventing\s+Bb4\+\.', 'Preventing the bishop check on b4.'),
    (r'Preventing\s+Nb5\.', 'Preventing the knight jump to b5.'),
    (r'Pinning\s+the\s+knight\s+and\s+threatening\s+Ne5\.', 'Pinning the knight and threatening a central knight jump.'),
    (r'\bBd2!\s*\(\s*2\s*points\s*\)\.\s*Driving\s+the\s+queen\s+back', 'Driving the queen back (2 points)'),
    (r'\bQxh5!!\s*\(\s*2\s*points\s*\)\.\s*The\s+immortal\s+queen\s+sacrifice!', 'The immortal queen sacrifice! (2 points)'),
    (r'\bBxh5\+!\s*Check!\s*The\s+king', 'Check with the bishop! The king'),
    (r'\bBxe7\+!\s*Removing\s+the\s+defender', 'Removing the defender'),
    (r'\bNd4!\s*\(\s*1\s*point\s*\)\.\s*Thematic\s+knight\s+centralization', 'Thematic knight centralization (1 point)'),
    (r'\bBe2!\s*White\s+prepares', 'White prepares'),
    (r'\bRxh5!\s*\(\s*2\s*points\s*\)\.\s*The\s+crushing\s+exchange\s+sacrifice', 'The crushing exchange sacrifice (2 points)'),
    (r'\bexd5!\s*Winning\s+a\s+crucial\s+central\s+pawn', 'Winning a crucial central pawn'),
    (r'\bQxd5!!\s*\(\s*2\s*points\s*\)\.\s*The\s+sensational\s+queen\s+sacrifice\s+trapping\s+Black\'s\s+king!', 'The sensational queen sacrifice trapping Black\'s king! (2 points)'),
    (r'\bBb5\+!\s*Dragging\s+the\s+king', 'Dragging the king'),
    (r'\baxb3!\s*Opening\s+the\s+a-file', 'Opening the a-file'),
    (r'\bBh2!\s*Preserving\s+the\s+bishop\s+pair\.', 'Preserving the bishop pair.'),
    (r'\bQc4!\s*Maintaining\s+the\s+pin', 'Maintaining the pin'),
    (r'\bBb1!\s*clearing\s+the\s+battery\s+for\s+Qd3!\.', 'the bishop clearing the battery for the queen.'),
    (r'\bBronstein\s+unleashes\s+Kg5!!', 'Bronstein unleashes an immortal king march'),
    (r'Unpinning\s+the\s+bishop\s+while\s+preparing\s+Nc3\.', 'Unpinning the bishop while preparing knight development.'),
    (r'\bRxe5!!\s*\(\s*2\s*points\s*\)\.\s*The\s+crushing\s+exchange\s+sacrifice', 'The crushing exchange sacrifice (2 points)'),
    (r'\bBxe5\+!\s*Check!\s*Shattering', 'Check with the bishop! Shattering'),
    (r'\bBb1!\s*\(\s*1\s*point\s*\)\.\s*Thematic\s+bishop\s+retreat\s+clearing\s+the\s+battery\s+for\s+Qd3!\.', 'Thematic bishop retreat clearing the battery for the queen! (1 point)'),
    (r'\bQd3!\s*Forcing\s+a\s+permanent\s+weakening', 'Forcing a permanent weakening'),
    (r'\bQe3!\s*Shifting\s+towards\s+the\s+kingside', 'Shifting towards the kingside'),
    (r'\bBxf6!\s*\(\s*2\s*points\s*\)\.\s*The\s+thematic\s+piece\s+sacrifice', 'The thematic piece sacrifice (2 points)'),
    (r'\bBxe6\+!\s*Removing\s+key\s+central\s+pawns', 'Removing key central pawns'),
    (r'\bBxc8!\s*Winning\s+the\s+exchange', 'Winning the exchange'),
    (r'\bBxh7\+!\s*\(\s*2\s*points\s*\)\.\s*The\s+classic\s+Greek\s+Gift\s+sacrifice', 'The classic Greek Gift sacrifice (2 points)'),
    (r'\bBxd6!\s*The\s+crucial\s+in-between\s+move', 'The crucial in-between move'),
    (r'\bQc2\+!\s*Decisive\s+fork\s+picking\s+off\s+the\s+c6-bishop', 'Decisive fork picking off the c6-bishop'),
    (r'\bKg5!!\s*\(\s*2\s*points\s*\)\.\s*Bronstein\s+calculates\s+26\s+plies\s+deep', 'Bronstein calculates 26 plies deep into a forced winning king march! (2 points)'),
    (r'\bRxg7!\s*The\s+temporary\s+rook\s+sacrifice', 'The temporary rook sacrifice'),
    (r'\bNxd7!\s*\(\s*1\s*point\s*\)\.\s*Liquidating\s+into\s+a\s+completely\s+winning\s+rook\s+endgame\.', 'Liquidating into a completely winning rook endgame (1 point).'),
    (r'\bNxf6!\s*Eliminating\s+the\s+knight', 'Eliminating the knight'),
    (r'\bKd1!\s*Neutralizing\s+the\s+pawn\.\s*White\s+wins\s+easily\.', 'Neutralizing the pawn. White wins easily.'),
    
    # 1.d6 specific comment moves
    (r'provoking\s+Nc3\.', 'provoking knight development to c3.'),
    (r'Preventing\s+\.\.\.Bg4,\s+but\s+slowing', 'Preventing bishop pin to g4, but slowing'),
    (r'threatening\s+\.\.\.Nxe4\.', 'threatening to win the central pawn.'),
    (r'blocking\s+Bf4\.', 'blocking the bishop diagonal.'),
    (r'threatening\s+mate\s+on\s+a2\s+while\s+threatening\s+Ra5\.', 'threatening mate on a2 while threatening the rook swing to a5.'),
    (r'devious\s+queen\s+pin\s*\(\s*Qd2!\s*\)', 'devious queen pin with the queen to d2'),
    (r'flank\s+knight\s*\(\s*Na6!?\s*\)', 'flank knight to a6'),
    (r'flank\s+knight\s*\(\s*Na6!\s*\)', 'flank knight to a6'),
    (r'opts\s+for\s+Bd2\s+to\s+sidestep', 'opts for the bishop to d2 to sidestep'),
    (r'centralization\s+Qd5\.', 'centralization of the queen to d5.'),
    (r'\bRa5\b', 'the rook to a5'),
    (r'Threatening\s+\.\.\.Nxe4\s+by\s+exploiting', 'Threatening central pawn capture by exploiting'),
    (r'shocking\s+deflection\s+\.\.\.Bh6!!\.', 'shocking bishop deflection to h6.'),
    (r'Preparing\s+\.\.\.Ba6\+\s+to\s+trade\s+off', 'Preparing a bishop check on a6 to trade off'),
    (r'The\s+pawn\s+is\s+immune\s+due\s+to\s+Nc5\+!', 'The pawn is immune due to the knight fork check on c5!'),
    (r'developing\s+move\s+Be3\?', 'developing bishop move to e3?'),
    (r'central\s+queen\s+on\s+d5\s*\[\s*Qd5\s*\]', 'central queen on d5'),
    (r'developing\s+move\s+Be3\?\s*\[\s*Be3\s*\]', 'developing bishop move to e3?'),
    
    # Model game subtitles in root comments like "MODEL GAME 9: TIMMAN - ... (5...Qd2)"
    (r'\(5\.\.\.Qd2\)', '(with early queen development)'),
    (r'\(6\.Na6\)', '(with knight on a6)'),
    (r'\(5\.\.\.Bd2\)', '(with bishop on d2)'),
    (r'\[Qd2\]', ''),
    (r'\[Na6\]', ''),
    (r'\[Bd2\]', ''),
    (r'\[Qd5\]', ''),
    (r'\[Be3\]', ''),
]

def clean_text(text: str) -> str:
    if not text:
        return text
    res = text
    for pat, rep in REPLACEMENTS:
        res = re.sub(pat, rep, res)
    return res

def clean_game_node(node):
    if node.comment:
        node.comment = clean_text(node.comment)
    for child in node.variations:
        clean_game_node(child)

def clean_game(game):
    headers = game.headers
    # 1. Event tag
    event = headers.get("Event", "")
    event = re.sub(r'^Chapter\s*0?\d+:\s*', '', event, flags=re.IGNORECASE)
    headers["Event"] = event
    
    # 2. Forbidden Chapter tag
    if "Chapter" in headers:
        del headers["Chapter"]
        
    # 3. White / Black player tags
    white = headers.get("White", "")
    black = headers.get("Black", "")
    
    if re.search(r'\b(Lakdawala|Yusupov)\b', white, re.IGNORECASE):
        headers["White"] = "White"
    if re.search(r'\b(Lakdawala|Yusupov)\b', black, re.IGNORECASE):
        if "Ilfeld" in black:
            headers["Black"] = "Ilfeld"
            headers["Site"] = "San Francisco"
        else:
            headers["Black"] = "Black"
            
    # Clean any Lakdawala in Black or White or Site
    for k in ["White", "Black", "Site", "Event", "Annotator", "Topic"]:
        if k in headers:
            headers[k] = clean_text(headers[k])
            
    # 4. Root comment and variation comments
    clean_game_node(game)
    return game

def process_file(path):
    print(f"Processing: {path}")
    games = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        while True:
            g = chess.pgn.read_game(f)
            if not g:
                break
            games.append(clean_game(g))
            
    # Save back
    with open(path, "w", encoding="utf-8") as f:
        for i, g in enumerate(games):
            if i > 0:
                f.write("\n\n")
            exporter = chess.pgn.FileExporter(f)
            g.accept(exporter)
            
    issues = validate_single_pgn(path)
    print(f" -> Issues remaining: {len(issues)}")
    if issues:
        for iss in issues[:5]:
            print("     *", iss)
    return len(issues)

def main():
    pgn_base = "My Courses PGN Database" if os.path.exists("My Courses PGN Database") else "PGN Database"
    target_dirs = [
        f"{pgn_base}/lakdawala_london_system",
        f"{pgn_base}/lakdawala_london_system/modules",
        "chapters/lakdawala_london_system/Chapter01_1_d5_with_early_e6",
        "chapters/lakdawala_london_system/Chapter02_1_d5_without_early_e6",
        "chapters/lakdawala_london_system/Chapter03_London_vs_Queens_Indian",
        f"{pgn_base}/lakdawala_1_d6",
        f"{pgn_base}/lakdawala_1_d6/modules",
        "chapters/lakdawala_1_d6/Chapter01_The_Default_Variation",
        "chapters/lakdawala_1_d6/Chapter02_Austrian_Attack_5_e5",
        "chapters/lakdawala_1_d6/Chapter03_Austrian_Attack_5_Bd3_and_Others",
    ]
    
    total_remaining = 0
    for d in target_dirs:
        for fname in os.listdir(d):
            if fname.endswith(".pgn"):
                p = os.path.join(d, fname)
                total_remaining += process_file(p)
                
    print(f"\n==========================================")
    print(f"ALL FILES PROCESSED. TOTAL REMAINING ISSUES: {total_remaining}")

if __name__ == "__main__":
    main()
