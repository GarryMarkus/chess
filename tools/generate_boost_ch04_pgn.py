import os
import sys
import chess
import chess.pgn
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from pgn_utils import create_game, process_lichess_exercises

def build_ch04_pgn():
    ch_dir = "chapters/yusupov_boost_1/Chapter04_Exploiting_weaknesses"
    out_pgn = os.path.join(ch_dir, "Chapter04_Exploiting_weaknesses.pgn")
    lic_json = os.path.join(ch_dir, "lichess_exercises.json")
    
    games = []

    # -------------------------------------------------------------
    # 1. THEORY GAMES (5 games / 11 diagram moments)
    # -------------------------------------------------------------
    # Theory 4.01: Euwe - Flohr, Amsterdam 1939
    h1 = {
        "Event": "Exploiting weaknesses - Euwe vs Flohr",
        "Site": "Amsterdam",
        "Date": "1939.??.??",
        "Round": "4.01",
        "White": "M. Euwe",
        "Black": "S. Flohr",
        "Result": "1-0",
        "FEN": "r3rbk1/pp1b1p1p/2p1pBp1/q7/3PP3/5Q2/PP2BPPP/2RR2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Weakness of the Dark Squares"
    }
    c1 = (
        "Position given as a starting diagram.\n\n"
        "White exploits the weakness of the dark squares around the black king."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gf6", "Gc5"], cal=["Wc1c5", "Wf3h5"])
    # 1. Rc5!
    n1 = g1.add_main_variation(chess.Move.from_uci("c1c5"))
    n1.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n1.comment = (
        "A surprising regrouping. The white rook arrives via the fifth rank to join the attack. "
        "White's position is so commanding that quieter play was also very strong."
    )
    # Sideline 1. a3
    n1_alt1 = g1.add_variation(chess.Move.from_uci("a2a3"))
    n1_alt1.comment = "Intending to double major pieces on the c-file and transfer to h3."
    n1_alt2 = n1_alt1.add_main_variation(chess.Move.from_uci("a8d8"))
    n1_alt3 = n1_alt2.add_main_variation(chess.Move.from_uci("c1c3"))
    n1_alt4 = n1_alt3.add_main_variation(chess.Move.from_uci("e8e7"))
    n1_alt5 = n1_alt4.add_main_variation(chess.Move.from_uci("f3f4"))
    n1_alt6 = n1_alt5.add_main_variation(chess.Move.from_uci("d8e8"))
    n1_alt7 = n1_alt6.add_main_variation(chess.Move.from_uci("c3h3"))
    n1_alt7.comment = "White builds an irresistible attack on the h-file."
    # Sideline 1... Bxc5
    n_bxc5 = n1.add_variation(chess.Move.from_uci("f8c5"))
    n_bxc5.nags.add(chess.pgn.NAG_MISTAKE)
    n_bxc5.comment = "If Black captures the rook."
    n_b2 = n_bxc5.add_main_variation(chess.Move.from_uci("d4c5"))
    n_b3 = n_b2.add_main_variation(chess.Move.from_uci("a5c7"))
    n_b4 = n_b3.add_main_variation(chess.Move.from_uci("f3e3"))
    n_b4.comment = "Threatening the decisive queen invasion to h6."
    n_b5 = n_b4.add_main_variation(chess.Move.from_uci("e6e5"))
    n_b6 = n_b5.add_main_variation(chess.Move.from_uci("e3h6"))
    n_b6.comment = "White wins easily because Black has no minor pieces to cover the dark squares."
    # Main: 1... Qxa2 2. Rh5!
    n2 = n1.add_main_variation(chess.Move.from_uci("a5a2"))
    n3 = n2.add_main_variation(chess.Move.from_uci("c5h5"))
    n3.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n3.comment = "Direct assault on the h7-square."
    # Sideline 2... gxh5
    n_gxh5 = n3.add_variation(chess.Move.from_uci("g6h5"))
    n_gxh5.nags.add(chess.pgn.NAG_MISTAKE)
    n_gxh5.comment = "If Black captures the rook."
    n_g2 = n_gxh5.add_main_variation(chess.Move.from_uci("f3g3"))
    n_g3 = n_g2.add_main_variation(chess.Move.from_uci("f8g7"))
    n_g4 = n_g3.add_main_variation(chess.Move.from_uci("f6g7"))
    n_g4.comment = "Forced checkmate follows quickly."
    # Sideline 2... Bg7
    n_bg7 = n3.add_variation(chess.Move.from_uci("f8g7"))
    n_bg2 = n_bg7.add_main_variation(chess.Move.from_uci("f6g7"))
    n_bg3 = n_bg2.add_main_variation(chess.Move.from_uci("g8g7"))
    n_bg4 = n_bg3.add_main_variation(chess.Move.from_uci("h5h7"))
    n_bg4.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n_bg5 = n_bg4.add_main_variation(chess.Move.from_uci("g7h7"))
    n_bg6 = n_bg5.add_main_variation(chess.Move.from_uci("f3f7"))
    n_bg7_node = n_bg6.add_main_variation(chess.Move.from_uci("h7h8"))
    n_bg8 = n_bg7_node.add_main_variation(chess.Move.from_uci("d1d3"))
    n_bg8.comment = "Decisive attack with mating nets."
    # Sideline 2... Qxb2
    n_qxb2 = n3.add_variation(chess.Move.from_uci("a2b2"))
    n_q2 = n_qxb2.add_main_variation(chess.Move.from_uci("e2f1"))
    n_q3 = n_q2.add_main_variation(chess.Move.from_uci("b2c2"))
    n_q4 = n_q3.add_main_variation(chess.Move.from_uci("f6e5"))
    n_q5 = n_q4.add_main_variation(chess.Move.from_uci("f7f5"))
    n_q6 = n_q5.add_main_variation(chess.Move.from_uci("h5h7"))
    n_q7 = n_q6.add_main_variation(chess.Move.from_uci("g8h7"))
    n_q8 = n_q7.add_main_variation(chess.Move.from_uci("f3h3"))
    n_q9 = n_q8.add_main_variation(chess.Move.from_uci("f8h6"))
    n_q10 = n_q9.add_main_variation(chess.Move.from_uci("e5f4"))
    n_q10.comment = "White wins decisive material."
    # Main: 2... e5 3. dxe5 Be6 4. Qf4
    n4 = n3.add_main_variation(chess.Move.from_uci("e6e5"))
    n5 = n4.add_main_variation(chess.Move.from_uci("d4e5"))
    n6 = n5.add_main_variation(chess.Move.from_uci("d7e6"))
    n7 = n6.add_main_variation(chess.Move.from_uci("f3f4"))
    n7.comment = "White prepares to hammer the weakened h7-point. The bishop on f6 severely restricts all black defensive tries."
    # 4... Qxb2 5. Bf1 Be7
    n8 = n7.add_main_variation(chess.Move.from_uci("a2b2"))
    n9 = n8.add_main_variation(chess.Move.from_uci("e2f1"))
    n10 = n9.add_main_variation(chess.Move.from_uci("f8e7"))
    # 6. Qh4?! Bc5! 7. Rh6 a5 8. Rd3!
    n11 = n10.add_main_variation(chess.Move.from_uci("f4h4"))
    n12 = n11.add_main_variation(chess.Move.from_uci("e7c5"))
    n13 = n12.add_main_variation(chess.Move.from_uci("h5h6"))
    # Sideline 7. Rxh7?? refuted by 7... Qxf2+
    n13_alt = n12.add_variation(chess.Move.from_uci("h5h7"))
    n13_alt.nags.add(chess.pgn.NAG_BLUNDER)
    n13_alt.comment = "Blunder attempt."
    n13_a2 = n13_alt.add_main_variation(chess.Move.from_uci("b2f2"))
    n13_a3 = n13_a2.add_main_variation(chess.Move.from_uci("h4f2"))
    n13_a4 = n13_a3.add_main_variation(chess.Move.from_uci("c5f2"))
    n13_a5 = n13_a4.add_main_variation(chess.Move.from_uci("g1f2"))
    n13_a6 = n13_a5.add_main_variation(chess.Move.from_uci("g8h7"))
    n13_a6.comment = "Black wins material."
    # Main: 7... a5 8. Rd3! Bxf2+ 9. Qxf2 Qxf2+ 10. Kxf2 a4
    n14 = n13.add_main_variation(chess.Move.from_uci("a7a5"))
    n15 = n14.add_main_variation(chess.Move.from_uci("d1d3"))
    n15.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n15.comment = "Reserves mobilized to defend f2 and prepare mating pressure."
    n16 = n15.add_main_variation(chess.Move.from_uci("c5f2"))
    n17 = n16.add_main_variation(chess.Move.from_uci("h4f2"))
    n18 = n17.add_main_variation(chess.Move.from_uci("b2f2"))
    n19 = n18.add_main_variation(chess.Move.from_uci("g1f2"))
    n20 = n19.add_main_variation(chess.Move.from_uci("a5a4"))
    # 11. Be2!
    n21 = n20.add_main_variation(chess.Move.from_uci("f1e2"))
    n21.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n21.comment = "Even with queens off the board, the dark-square assault continues unabated."
    # Sideline 11... a3 (branch from n21)
    n21_alt = n21.add_variation(chess.Move.from_uci("a4a3"))
    n21_a2 = n21_alt.add_main_variation(chess.Move.from_uci("g2g4"))
    n21_a3 = n21_a2.add_main_variation(chess.Move.from_uci("a3a2"))
    n21_a4 = n21_a3.add_main_variation(chess.Move.from_uci("h6h7"))
    n21_a5 = n21_a4.add_main_variation(chess.Move.from_uci("g8h7"))
    n21_a6 = n21_a5.add_main_variation(chess.Move.from_uci("d3h3"))
    n21_a7 = n21_a6.add_main_variation(chess.Move.from_uci("h7g8"))
    n21_a8 = n21_a7.add_main_variation(chess.Move.from_uci("h3h8"))
    n21_a8.comment = "Checkmate!"
    # Main continuation: 11... Ra5 12. g4 Rxe5 13. Bxe5 Bc4 14. Rdh3 Bxe2 15. Bf6 Re6 16. e5 Bxg4 17. Rxh7 Rxf6+ 18. exf6 1-0
    n22 = n21.add_main_variation(chess.Move.from_uci("a8a5"))
    n23 = n22.add_main_variation(chess.Move.from_uci("g2g4"))
    n24 = n23.add_main_variation(chess.Move.from_uci("a5e5"))
    n25 = n24.add_main_variation(chess.Move.from_uci("f6e5"))
    n26 = n25.add_main_variation(chess.Move.from_uci("e6c4"))
    n27 = n26.add_main_variation(chess.Move.from_uci("d3h3"))
    n28 = n27.add_main_variation(chess.Move.from_uci("c4e2"))
    n29 = n28.add_main_variation(chess.Move.from_uci("e5f6"))
    n30 = n29.add_main_variation(chess.Move.from_uci("e8e6"))
    n31 = n30.add_main_variation(chess.Move.from_uci("e4e5"))
    n32 = n31.add_main_variation(chess.Move.from_uci("e2g4"))
    n33 = n32.add_main_variation(chess.Move.from_uci("h6h7"))
    n34 = n33.add_main_variation(chess.Move.from_uci("e6f6"))
    # Sideline 17... Bxh3 18. Rh8#
    n34_alt = n33.add_variation(chess.Move.from_uci("g4h3"))
    n34_a2 = n34_alt.add_main_variation(chess.Move.from_uci("h7h8"))
    n34_a2.comment = "Checkmate!"
    # Main 18. exf6
    n35 = n34.add_main_variation(chess.Move.from_uci("e5f6"))
    n35.comment = "The passed pawn and active rook easily decide the endgame. Black resigns."
    games.append(g1)

    # Theory 4.02: White vs Miles, Bugojno 1986
    h2 = {
        "Event": "Exploiting weaknesses - Master Game 02",
        "Site": "Bugojno",
        "Date": "1986.??.??",
        "Round": "4.02",
        "White": "White",
        "Black": "A. Miles",
        "Result": "1-0",
        "FEN": "r1bqkb1r/5p1p/p2p2p1/2pPp3/Pp2P3/3B4/1PPN1PPP/R2Q1RK1 w kq - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Creating an Outpost and the Principle of Two Weaknesses"
    }
    c2 = (
        "Position given as a starting diagram.\n\n"
        "White has a natural outpost on c4. By advancing the a-pawn, White creates a second outpost on b6 "
        "and prepares to open the b-file against Black's queenside weaknesses."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gc4", "Gb6"], cal=["Wa4a5", "Wd2c4"])
    # 1. a5! Bh6 2. Nc4 O-O 3. c3 bxc3 4. bxc3 f5 5. Rb1 fxe4 6. Bxe4 Rf4 7. Qe2 Bf8 8. Nb6 Ra7 9. Nxc8! Qxc8 10. Rb6
    n = g2.add_main_variation(chess.Move.from_uci("a4a5"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "Establishing a firm outpost on b6 and fixing the black backward pawn on a6."
    n = n.add_main_variation(chess.Move.from_uci("f8h6"))
    n = n.add_main_variation(chess.Move.from_uci("d2c4"))
    n = n.add_main_variation(chess.Move.from_uci("e8g8"))
    n = n.add_main_variation(chess.Move.from_uci("c2c3"))
    # Sideline 3... f5!?
    n_alt_f5 = n.add_variation(chess.Move.from_uci("f7f5"))
    n_alt_f5.comment = "Alternative central thrust."
    n_af2 = n_alt_f5.add_main_variation(chess.Move.from_uci("c3b4"))
    n_af3 = n_af2.add_main_variation(chess.Move.from_uci("c5b4"))
    n_af4 = n_af3.add_main_variation(chess.Move.from_uci("c4b6"))
    n_af4.comment = "The b4-pawn becomes an enduring weakness."
    # Main 3... bxc3 4. bxc3 f5 5. Rb1 fxe4 6. Bxe4 Rf4 7. Qe2 Bf8
    n = n.add_main_variation(chess.Move.from_uci("b4c3"))
    n = n.add_main_variation(chess.Move.from_uci("b2c3"))
    n = n.add_main_variation(chess.Move.from_uci("f7f5"))
    n = n.add_main_variation(chess.Move.from_uci("a1b1"))
    n = n.add_main_variation(chess.Move.from_uci("f5e4"))
    n = n.add_main_variation(chess.Move.from_uci("d3e4"))
    n = n.add_main_variation(chess.Move.from_uci("f8f4"))
    n = n.add_main_variation(chess.Move.from_uci("d1e2"))
    n = n.add_main_variation(chess.Move.from_uci("h6f8"))
    # 8. Nb6 Ra7 9. Nxc8! Qxc8 10. Rb6
    n = n.add_main_variation(chess.Move.from_uci("c4b6"))
    n = n.add_main_variation(chess.Move.from_uci("a8a7"))
    n_nxc8 = n.add_main_variation(chess.Move.from_uci("b6c8"))
    n_nxc8.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n_nxc8.comment = "The knight was strong on b6, but it blocked the b-file. Cashing it in opens the file for the rooks to attack a6 directly."
    n = n_nxc8.add_main_variation(chess.Move.from_uci("d8c8"))
    n = n.add_main_variation(chess.Move.from_uci("b1b6"))
    # 10... Be7 11. g3 Rf8 12. Kg2 Qd7 13. Ra1! Rfa8 14. h4!
    n = n.add_main_variation(chess.Move.from_uci("f8e7"))
    n = n.add_main_variation(chess.Move.from_uci("g2g3"))
    n = n.add_main_variation(chess.Move.from_uci("f4f8"))
    n = n.add_main_variation(chess.Move.from_uci("g1g2"))
    n = n.add_main_variation(chess.Move.from_uci("c8d7"))
    n = n.add_main_variation(chess.Move.from_uci("f1a1"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "Prophylaxis: defending against queenside counterplay before launching kingside expansion."
    n = n.add_main_variation(chess.Move.from_uci("f8a8"))
    n = n.add_main_variation(chess.Move.from_uci("h2h4"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "The principle of two weaknesses: tying Black down to a6 on the queenside, then attacking on the kingside."
    # 14... Bd8 15. Rbb1 Rb7 16. Rxb7 Qxb7 17. h5! g5 18. Qg4 Qe7 19. h6!
    n = n.add_main_variation(chess.Move.from_uci("e7d8"))
    n = n.add_main_variation(chess.Move.from_uci("b6b1"))
    n = n.add_main_variation(chess.Move.from_uci("a7b7"))
    n = n.add_main_variation(chess.Move.from_uci("b1b7"))
    n = n.add_main_variation(chess.Move.from_uci("d7b7"))
    n = n.add_main_variation(chess.Move.from_uci("h4h5"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "Creating a second decisive weakness. Opposite-colored bishops favor the attacker who holds the initiative."
    n = n.add_main_variation(chess.Move.from_uci("g6g5"))
    n = n.add_main_variation(chess.Move.from_uci("e2g4"))
    n = n.add_main_variation(chess.Move.from_uci("b7e7"))
    n = n.add_main_variation(chess.Move.from_uci("h5h6"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "The wedge pawn on h6 paralyzes Black's kingside."
    # 19... Rb8 20. Bd3 Qf7 21. Bxa6 Qxd5+ 22. Kg1 e4 23. Bc8 Qe5 24. Qe6+ Kf8 25. Qxe5 dxe5 26. Bf5 Rb7 27. a6 Ra7 28. Bxe4 g4 29. Bb7!
    n = n.add_main_variation(chess.Move.from_uci("a8b8"))
    n = n.add_main_variation(chess.Move.from_uci("e4d3"))
    n = n.add_main_variation(chess.Move.from_uci("e7f7"))
    n = n.add_main_variation(chess.Move.from_uci("d3a6"))
    n = n.add_main_variation(chess.Move.from_uci("f7d5"))
    n = n.add_main_variation(chess.Move.from_uci("g2g1"))
    n = n.add_main_variation(chess.Move.from_uci("e5e4"))
    n = n.add_main_variation(chess.Move.from_uci("a6c8"))
    n = n.add_main_variation(chess.Move.from_uci("d5e5"))
    n = n.add_main_variation(chess.Move.from_uci("g4e6"))
    n = n.add_main_variation(chess.Move.from_uci("g8f8"))
    n = n.add_main_variation(chess.Move.from_uci("e6e5"))
    n = n.add_main_variation(chess.Move.from_uci("d6e5"))
    n = n.add_main_variation(chess.Move.from_uci("c8f5"))
    n = n.add_main_variation(chess.Move.from_uci("b8b7"))
    n = n.add_main_variation(chess.Move.from_uci("a5a6"))
    n = n.add_main_variation(chess.Move.from_uci("b7a7"))
    n = n.add_main_variation(chess.Move.from_uci("f5e4"))
    n = n.add_main_variation(chess.Move.from_uci("g5g4"))
    n = n.add_main_variation(chess.Move.from_uci("e4b7"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "Completely entombing Black's rook on a7. Black effectively plays a rook down."
    # 29... Bg5 30. Ra5 Be7 31. Ra4 Kf7 32. Rxg4 Bf8 33. Kg2 Bxh6 34. Kf3 Bf8 35. Rh4 h6 36. Ke4 Ke6 37. c4 1-0
    n = n.add_main_variation(chess.Move.from_uci("d8g5"))
    n = n.add_main_variation(chess.Move.from_uci("a1a5"))
    n = n.add_main_variation(chess.Move.from_uci("g5e7"))
    n = n.add_main_variation(chess.Move.from_uci("a5a4"))
    n = n.add_main_variation(chess.Move.from_uci("f8f7"))
    n = n.add_main_variation(chess.Move.from_uci("a4g4"))
    n = n.add_main_variation(chess.Move.from_uci("e7f8"))
    n = n.add_main_variation(chess.Move.from_uci("g1g2"))
    n = n.add_main_variation(chess.Move.from_uci("f8h6"))
    n = n.add_main_variation(chess.Move.from_uci("g2f3"))
    n = n.add_main_variation(chess.Move.from_uci("h6f8"))
    n = n.add_main_variation(chess.Move.from_uci("g4h4"))
    n = n.add_main_variation(chess.Move.from_uci("h7h6"))
    n = n.add_main_variation(chess.Move.from_uci("f3e4"))
    n = n.add_main_variation(chess.Move.from_uci("f7e6"))
    n = n.add_main_variation(chess.Move.from_uci("c3c4"))
    n.comment = "White controls the whole board. Black resigns."
    games.append(g2)

    # Theory 4.03: Botvinnik - Chekhover, Leningrad 1938
    h3 = {
        "Event": "Exploiting weaknesses - Botvinnik vs Chekhover",
        "Site": "Leningrad",
        "Date": "1938.??.??",
        "Round": "4.03",
        "White": "M. Botvinnik",
        "Black": "V. Chekhover",
        "Result": "1-0",
        "FEN": "3rr1k1/pp3pp1/2n2q1p/2p1p3/2P1Q3/2P1PB2/P4PPP/3R1RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Controlling the Central Outpost d5"
    }
    c3 = (
        "Position given as a starting diagram.\n\n"
        "Although White has doubled c-pawns, his firm control over the central d5-outpost "
        "and superior bishop activity guarantee a lasting positional advantage."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gd5"], cal=["Wd1d5", "Wf3g4"])
    # 1. Rd5
    n = g3.add_main_variation(chess.Move.from_uci("d1d5"))
    n.comment = "Occupying the central outpost."
    # Sideline 1... Rxd5 (branch from n)
    n_alt_r = n.add_variation(chess.Move.from_uci("d8d5"))
    n_ar2 = n_alt_r.add_main_variation(chess.Move.from_uci("c4d5"))
    n_ar3 = n_ar2.add_main_variation(chess.Move.from_uci("c6e7"))
    n_ar4 = n_ar3.add_main_variation(chess.Move.from_uci("d5d6"))
    n_ar5 = n_ar4.add_main_variation(chess.Move.from_uci("f6d6"))
    n_ar6 = n_ar5.add_main_variation(chess.Move.from_uci("e4b7"))
    n_ar6.comment = "White wins a pawn."
    # Main 1... b6 2. Rfd1 Na5 3. h3
    n = n.add_main_variation(chess.Move.from_uci("b7b6"))
    n = n.add_main_variation(chess.Move.from_uci("f1d1"))
    n = n.add_main_variation(chess.Move.from_uci("c6a5"))
    n = n.add_main_variation(chess.Move.from_uci("h2h3"))
    n = n.add_main_variation(chess.Move.from_uci("d8d5"))
    n = n.add_main_variation(chess.Move.from_uci("d1d5"))
    n = n.add_main_variation(chess.Move.from_uci("f6e7"))
    n = n.add_main_variation(chess.Move.from_uci("f3g4"))
    n.comment = "Threatening to invade on d7."
    n = n.add_main_variation(chess.Move.from_uci("e7b7"))
    n = n.add_main_variation(chess.Move.from_uci("g4f5"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "Renewing the threats against d7 and the e5-pawn."
    # Sideline 6... g6
    n_g6 = n.add_variation(chess.Move.from_uci("g7g6"))
    n_g6_2 = n_g6.add_main_variation(chess.Move.from_uci("f5g6"))
    n_g6_3 = n_g6_2.add_main_variation(chess.Move.from_uci("f7g6"))
    n_g6_4 = n_g6_3.add_main_variation(chess.Move.from_uci("e4g6"))
    n_g6_5 = n_g6_4.add_main_variation(chess.Move.from_uci("g8f8"))
    n_g6_6 = n_g6_5.add_main_variation(chess.Move.from_uci("d5d6"))
    n_g6_6.comment = "Decisive invasion."
    # Main 6... Qb8 7. Rd7 Rd8 8. Qxe5! Nxc4 9. Qxb8 Rxb8 10. Be4!
    n = n.add_main_variation(chess.Move.from_uci("b7b8"))
    n = n.add_main_variation(chess.Move.from_uci("d5d7"))
    n = n.add_main_variation(chess.Move.from_uci("e8d8"))
    n = n.add_main_variation(chess.Move.from_uci("e4e5"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    # Sideline 8... Qxe5 9. Rxd8+
    n_alt_qx = n.add_variation(chess.Move.from_uci("b8e5"))
    n_qx2 = n_alt_qx.add_main_variation(chess.Move.from_uci("d7d8"))
    n_qx2.comment = "Winning a rook on the spot."
    # Main 8... Nxc4 9. Qxb8 Rxb8 10. Be4!
    n = n.add_main_variation(chess.Move.from_uci("a5c4"))
    n = n.add_main_variation(chess.Move.from_uci("e5b8"))
    n = n.add_main_variation(chess.Move.from_uci("d8b8"))
    n = n.add_main_variation(chess.Move.from_uci("f5e4"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "Coordinating against the backward f7-weakness while keeping Black's knight stranded."
    # 10... Na3 11. Bd5 Rf8 12. e4 a5 13. c4 b5 14. cxb5 Nxb5 15. e5 a4 16. f4 Nd4 17. Kf2 g5 18. g3 gxf4 19. gxf4 Ne6 20. Ke3 c4 21. f5 Nc5 22. Rc7 Nd3 23. e6 fxe6 24. fxe6 Re8 25. e7+ Kg7 26. Bc6 1-0
    n = n.add_main_variation(chess.Move.from_uci("c4a3"))
    n = n.add_main_variation(chess.Move.from_uci("e4d5"))
    n = n.add_main_variation(chess.Move.from_uci("b8f8"))
    n = n.add_main_variation(chess.Move.from_uci("e3e4"))
    n = n.add_main_variation(chess.Move.from_uci("a7a5"))
    n = n.add_main_variation(chess.Move.from_uci("c3c4"))
    n = n.add_main_variation(chess.Move.from_uci("b6b5"))
    n = n.add_main_variation(chess.Move.from_uci("c4b5"))
    n = n.add_main_variation(chess.Move.from_uci("a3b5"))
    n = n.add_main_variation(chess.Move.from_uci("e4e5"))
    n = n.add_main_variation(chess.Move.from_uci("a5a4"))
    n = n.add_main_variation(chess.Move.from_uci("f2f4"))
    n = n.add_main_variation(chess.Move.from_uci("b5d4"))
    n = n.add_main_variation(chess.Move.from_uci("g1f2"))
    n = n.add_main_variation(chess.Move.from_uci("g7g5"))
    n = n.add_main_variation(chess.Move.from_uci("g2g3"))
    n = n.add_main_variation(chess.Move.from_uci("g5f4"))
    n = n.add_main_variation(chess.Move.from_uci("g3f4"))
    n = n.add_main_variation(chess.Move.from_uci("d4e6"))
    n = n.add_main_variation(chess.Move.from_uci("f2e3"))
    n = n.add_main_variation(chess.Move.from_uci("c5c4"))
    n = n.add_main_variation(chess.Move.from_uci("f4f5"))
    n = n.add_main_variation(chess.Move.from_uci("e6c5"))
    n = n.add_main_variation(chess.Move.from_uci("d7c7"))
    n = n.add_main_variation(chess.Move.from_uci("c5d3"))
    n = n.add_main_variation(chess.Move.from_uci("e5e6"))
    n = n.add_main_variation(chess.Move.from_uci("f7e6"))
    n = n.add_main_variation(chess.Move.from_uci("f5e6"))
    n = n.add_main_variation(chess.Move.from_uci("f8e8"))
    n = n.add_main_variation(chess.Move.from_uci("e6e7"))
    n = n.add_main_variation(chess.Move.from_uci("g8g7"))
    n = n.add_main_variation(chess.Move.from_uci("d5c6"))
    n.comment = "A masterpiece of positional restriction and exploiting outposts. Black resigns."
    games.append(g3)

    # Theory 4.04: Feigin - Flohr, Kemeri 1937
    h4 = {
        "Event": "Exploiting weaknesses - Feigin vs Flohr",
        "Site": "Kemeri",
        "Date": "1937.??.??",
        "Round": "4.04",
        "White": "M. Feigin",
        "Black": "S. Flohr",
        "Result": "0-1",
        "FEN": "4rr1k/1p1q3p/p1pb4/3p4/3P3N/3R1PPn/PP4Q1/2R1B2K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Breaking Up the Kingside Pawn Structure"
    }
    c4 = (
        "Position given as a starting diagram.\n\n"
        "The compact white pawn shelter around the king is shattered by an exchange on h4, "
        "provoking irreversible dark-square weaknesses."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gh4", "Gf5"], cal=["Wd6e7", "Wd7f5"])
    # 1... Be7! 2. Bd2 Bxh4 3. gxh4 Qf5 4. Rb3 Rg8 5. Qh2 Re6 6. Rf1 Nf2+! 0-1
    n = g4.add_main_variation(chess.Move.from_uci("d6e7"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "Attacking the knight defending the weak points."
    # Sideline 1... Rg8
    n_rg8 = g4.add_variation(chess.Move.from_uci("f8g8"))
    n_rg8.comment = "Also an active attacking try."
    # Main 2. Bd2 Bxh4 3. gxh4 Qf5 4. Rb3 Rg8 5. Qh2 Re6 6. Rf1 Nf2+!
    n = n.add_main_variation(chess.Move.from_uci("e1d2"))
    n = n.add_main_variation(chess.Move.from_uci("e7h4"))
    n = n.add_main_variation(chess.Move.from_uci("g3h4"))
    n = n.add_main_variation(chess.Move.from_uci("d7f5"))
    n.comment = "Forking the rook on d3 and infiltrating through the weakened light squares."
    n = n.add_main_variation(chess.Move.from_uci("d3b3"))
    n = n.add_main_variation(chess.Move.from_uci("f8g8"))
    n = n.add_main_variation(chess.Move.from_uci("g2h2"))
    n = n.add_main_variation(chess.Move.from_uci("e8e6"))
    n.comment = "Threatening to double rooks on the g-file."
    n = n.add_main_variation(chess.Move.from_uci("c1f1"))
    n_nf2 = n.add_main_variation(chess.Move.from_uci("h3f2"))
    n_nf2.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n_nf2.comment = "Decisive deflection sacrifice forcing checkmate."
    # Sideline 7. Rxf2
    n_rxf2 = n_nf2.add_variation(chess.Move.from_uci("f1f2"))
    n_r2 = n_rxf2.add_main_variation(chess.Move.from_uci("f5b1"))
    n_r3 = n_r2.add_main_variation(chess.Move.from_uci("f2f1"))
    n_r4 = n_r3.add_main_variation(chess.Move.from_uci("b1f1"))
    n_r4.comment = "Checkmate!"
    # Main 7. Qxf2 Qh3+ 8. Qh2 Qxf1+ 0-1
    n = n_nf2.add_main_variation(chess.Move.from_uci("h2f2"))
    n = n.add_main_variation(chess.Move.from_uci("f5h3"))
    n = n.add_main_variation(chess.Move.from_uci("f2h2"))
    n = n.add_main_variation(chess.Move.from_uci("h3f1"))
    n.comment = "White resigns."
    games.append(g4)

    # Theory 4.05: Renet - Black, Dubai 1986
    h5 = {
        "Event": "Exploiting weaknesses - Renet vs Master Game",
        "Site": "Dubai",
        "Date": "1986.??.??",
        "Round": "4.05",
        "White": "O. Renet",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "2rr2k1/4q1pp/1pbRp1n1/p1p1Pp2/P1P1p3/1PQ1P1P1/1B3PBP/3R2K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Repositioning Knights to Defend Weak Points"
    }
    c5 = (
        "Position given as a starting diagram.\n\n"
        "White possesses an apparently dangerous outpost on d6, but can only support it with major pieces. "
        "Black masterfully redeploys the knight to fortify the critical defensive squares."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gd6", "Gf7"], cal=["Wg6h8", "Wh8f7"])
    # 1... Nh8! 2. Kf1 Nf7 3. Rxd8+ Rxd8 4. Rxd8+ Qxd8 0-1
    n = g5.add_main_variation(chess.Move.from_uci("g6h8"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "Rerouting the knight via h8 to f7 to eliminate White's pressure on d6."
    n = n.add_main_variation(chess.Move.from_uci("g1f1"))
    n = n.add_main_variation(chess.Move.from_uci("h8f7"))
    n = n.add_main_variation(chess.Move.from_uci("d6d8"))
    n = n.add_main_variation(chess.Move.from_uci("c8d8"))
    n = n.add_main_variation(chess.Move.from_uci("d1d8"))
    n = n.add_main_variation(chess.Move.from_uci("e7d8"))
    n.comment = "Black stands better as both white bishops are completely passive. White resigns."
    games.append(g5)

    # -------------------------------------------------------------
    # 2. BOOK EXERCISES (12 games)
    # -------------------------------------------------------------
    # Ex 4-1: Aratovsky - Tolush, Leningrad 1948
    he1 = {
        "Event": "Exploiting weaknesses - Exercise 4-1",
        "Site": "Leningrad",
        "Date": "1948.??.??",
        "Round": "4.E01",
        "White": "White to move",
        "Black": "N. Aratovsky vs A. Tolush",
        "Result": "1-0",
        "FEN": "6k1/ppp1rn1p/3rN1p1/q2Pp3/2P5/8/PP2Q1PP/1K1RR3 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce1 = (
        "EXERCISE 4-1 (*)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win (1 point).\n\n"
        "Target: Exploit Black's weaknesses on the kingside."
    )
    ge1 = create_game(he1, fen=he1["FEN"], comment=ce1, csl=["Gf6", "Ge6"], cal=["We2f3", "Wf3f6"])
    ne = ge1.add_main_variation(chess.Move.from_uci("e2f3"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Threatening the decisive queen invasion to f6 (1 point)."
    ne_b6 = ne.add_main_variation(chess.Move.from_uci("d6b6"))
    # Sideline 2. Qf6? (branch from ne_b6)
    ne_alt = ne_b6.add_variation(chess.Move.from_uci("f3f6"))
    ne_alt.nags.add(chess.pgn.NAG_MISTAKE)
    ne_alt.comment = "Impatient try."
    ne_a2 = ne_alt.add_main_variation(chess.Move.from_uci("b6b2"))
    ne_a3 = ne_a2.add_main_variation(chess.Move.from_uci("b1b2"))
    ne_a4 = ne_a3.add_main_variation(chess.Move.from_uci("a5b4"))
    ne_a4.comment = "Black secures perpetual check."
    # Main continuation: 2. b3 Qa3 3. Rd3 Qb4 4. Rc1 e4 5. Qf6!
    ne = ne_b6.add_main_variation(chess.Move.from_uci("b2b3"))
    ne = ne.add_main_variation(chess.Move.from_uci("a5a3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d1d3"))
    ne = ne.add_main_variation(chess.Move.from_uci("a3b4"))
    ne = ne.add_main_variation(chess.Move.from_uci("e1c1"))
    ne = ne.add_main_variation(chess.Move.from_uci("e5e4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f3f6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Decisive penetration."
    ne = ne.add_main_variation(chess.Move.from_uci("b6e6"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5e6"))
    ne = ne.add_main_variation(chess.Move.from_uci("e4d3"))
    ne = ne.add_main_variation(chess.Move.from_uci("c1f1"))
    ne.comment = "White forces mate or massive material gain. Black resigns."
    games.append(ge1)

    # Ex 4-2: Opocensky - Flohr, Prague 1928
    he2 = {
        "Event": "Exploiting weaknesses - Exercise 4-2",
        "Site": "Prague",
        "Date": "1928.??.??",
        "Round": "4.E02",
        "White": "Black to move",
        "Black": "K. Opocensky vs S. Flohr",
        "Result": "0-1",
        "FEN": "5b2/p7/2p3p1/3k2Pp/P2r1B1P/1PR2PK1/8/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce2 = (
        "EXERCISE 4-2 (**)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win (2 points).\n\n"
        "Target: Exploit White's uncoordinated pieces and dark squares."
    )
    ge2 = create_game(he2, fen=he2["FEN"], comment=ce2, csl=["Gc3", "Gb4"], cal=["Wf8b4"])
    ne = ge2.add_main_variation(chess.Move.from_uci("f8b4"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Exploiting the dark squares and attacking the pinned c3-rook (1 point)."
    # Sideline 2. Rc2
    ne_rc2 = ne.add_variation(chess.Move.from_uci("c3c2"))
    ne_rc2.nags.add(chess.pgn.NAG_MISTAKE)
    ne_rc2.comment = "If White retreats to c2."
    ne_rc2_a = ne_rc2.add_main_variation(chess.Move.from_uci("b4e1"))
    ne_rc2_a.comment = "White loses the bishop."
    # Sideline 2. Re3
    ne_re3 = ne.add_variation(chess.Move.from_uci("c3e3"))
    ne_re3.comment = "Defensive attempt."
    ne_re3_a = ne_re3.add_main_variation(chess.Move.from_uci("d4f4"))
    ne_re3_b = ne_re3_a.add_main_variation(chess.Move.from_uci("g3f4"))
    ne_re3_c = ne_re3_b.add_main_variation(chess.Move.from_uci("b4d6"))
    ne_re3_c.comment = "Skewering the king and winning decisive material (another 1 point)."
    # Main 2. Rc4 Be1+ 3. Kg2 Rxc4 4. bxc4+ Kxc4
    ne = ne.add_main_variation(chess.Move.from_uci("c3c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b4e1"))
    ne = ne.add_main_variation(chess.Move.from_uci("g3g2"))
    ne = ne.add_main_variation(chess.Move.from_uci("d4c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b3c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4b8"))
    ne = ne.add_main_variation(chess.Move.from_uci("e1h4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f3f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("a7a6"))
    ne = ne.add_main_variation(chess.Move.from_uci("b8e5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c4d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4f5"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5e5"))
    ne.comment = "Black converts the extra piece easily. White resigns."
    games.append(ge2)

    # Ex 4-3: Flohr - Sultan Khan, Hastings 1932/3
    he3 = {
        "Event": "Exploiting weaknesses - Exercise 4-3",
        "Site": "Hastings",
        "Date": "1932.??.??",
        "Round": "4.E03",
        "White": "White to move",
        "Black": "S. Flohr vs Sultan Khan",
        "Result": "1-0",
        "FEN": "2kr3r/p1pp1p2/1pn3p1/8/2PPN2p/8/PP3PPP/2KR3R w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce3 = (
        "EXERCISE 4-3 (*)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and gain a clear positional advantage (1 point).\n\n"
        "Target: Establish an outpost on f6."
    )
    ge3 = create_game(he3, fen=he3["FEN"], comment=ce3, csl=["Gf6"], cal=["We4f6"])
    ne = ge3.add_main_variation(chess.Move.from_uci("e4f6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Occupying the key outpost on f6 (1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("g6g5"))
    ne = ne.add_main_variation(chess.Move.from_uci("h1e1"))
    ne.comment = "Seizing the open e-file with the plan of d5 followed by invading the seventh rank."
    ne = ne.add_main_variation(chess.Move.from_uci("d7d6"))
    ne = ne.add_main_variation(chess.Move.from_uci("h2h3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d8f8"))
    ne = ne.add_main_variation(chess.Move.from_uci("f2f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("g5f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("e1f1"))
    ne = ne.add_main_variation(chess.Move.from_uci("h8h6"))
    ne = ne.add_main_variation(chess.Move.from_uci("f1f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("h6g6"))
    ne = ne.add_main_variation(chess.Move.from_uci("d1d2"))
    ne.comment = "White dominates the board with complete control. Black resigns."
    games.append(ge3)

    # Ex 4-4: Rubinstein - Selezniev
    he4 = {
        "Event": "Exploiting weaknesses - Exercise 4-4",
        "Site": "Match",
        "Date": "1920.??.??",
        "Round": "4.E04",
        "White": "White to move",
        "Black": "A. Rubinstein vs A. Selezniev",
        "Result": "1-0",
        "FEN": "7r/2k4p/5R2/1ppp2P1/p6P/P1P3K1/2P5/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce4 = (
        "EXERCISE 4-4 (*)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win (1 point).\n\n"
        "Target: Attack the isolated weakness on h7."
    )
    ge4 = create_game(he4, fen=he4["FEN"], comment=ce4, csl=["Gh7"], cal=["Wf6h6"])
    ne = ge4.add_main_variation(chess.Move.from_uci("f6h6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Targeting the backward pawn on h7; the threat is g6 (1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("b5b4"))
    ne = ne.add_main_variation(chess.Move.from_uci("c3b4"))
    ne = ne.add_main_variation(chess.Move.from_uci("c5b4"))
    ne = ne.add_main_variation(chess.Move.from_uci("a3b4"))
    ne = ne.add_main_variation(chess.Move.from_uci("h8a8"))
    ne = ne.add_main_variation(chess.Move.from_uci("h6h7"))
    ne = ne.add_main_variation(chess.Move.from_uci("c7b6"))
    ne = ne.add_main_variation(chess.Move.from_uci("h7f7"))
    ne = ne.add_main_variation(chess.Move.from_uci("a4a3"))
    ne = ne.add_main_variation(chess.Move.from_uci("f7f1"))
    ne = ne.add_main_variation(chess.Move.from_uci("a3a2"))
    ne = ne.add_main_variation(chess.Move.from_uci("f1a1"))
    ne = ne.add_main_variation(chess.Move.from_uci("b6b5"))
    ne = ne.add_main_variation(chess.Move.from_uci("g5g6"))
    ne = ne.add_main_variation(chess.Move.from_uci("b5b4"))
    ne = ne.add_main_variation(chess.Move.from_uci("h4h5"))
    ne.comment = "The connected passed pawns march forward decisively. Black resigns."
    games.append(ge4)

    # Ex 4-5: Schlage - Nimzowitsch, Berlin 1928
    he5 = {
        "Event": "Exploiting weaknesses - Exercise 4-5",
        "Site": "Berlin",
        "Date": "1928.??.??",
        "Round": "4.E05",
        "White": "Black to move",
        "Black": "W. Schlage vs A. Nimzowitsch",
        "Result": "0-1",
        "FEN": "8/8/4k3/1p1b2pn/1P2p3/2P4P/3N3K/4N3 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce5 = (
        "EXERCISE 4-5 (*)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win (1 point).\n\n"
        "Target: Attack the c3-weakness and maneuver to e2."
    )
    ge5 = create_game(he5, fen=he5["FEN"], comment=ce5, csl=["Gc3", "Gf4"], cal=["Wh5f4", "Wf4e2"])
    ne = ge5.add_main_variation(chess.Move.from_uci("h5f4"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Targeting the backward pawn on c3 and bringing the knight to e2 (1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("e1c2"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4e2"))
    ne = ne.add_main_variation(chess.Move.from_uci("d2b1"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("h2g2"))
    ne = ne.add_main_variation(chess.Move.from_uci("c4d3"))
    ne = ne.add_main_variation(chess.Move.from_uci("c2a3"))
    ne = ne.add_main_variation(chess.Move.from_uci("e2f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("g2f2"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("f2g3"))
    ne = ne.add_main_variation(chess.Move.from_uci("e4e3"))
    ne = ne.add_main_variation(chess.Move.from_uci("g3f3"))
    ne = ne.add_main_variation(chess.Move.from_uci("e6e5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c3c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b5c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b4b5"))
    ne = ne.add_main_variation(chess.Move.from_uci("e5d6"))
    ne = ne.add_main_variation(chess.Move.from_uci("b5b6"))
    ne = ne.add_main_variation(chess.Move.from_uci("d6c6"))
    ne = ne.add_main_variation(chess.Move.from_uci("b6b7"))
    ne = ne.add_main_variation(chess.Move.from_uci("c6b7"))
    ne = ne.add_main_variation(chess.Move.from_uci("a3b5"))
    ne = ne.add_main_variation(chess.Move.from_uci("d3b1"))
    ne = ne.add_main_variation(chess.Move.from_uci("b5d6"))
    ne = ne.add_main_variation(chess.Move.from_uci("b7c7"))
    ne = ne.add_main_variation(chess.Move.from_uci("d6c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b1f5"))
    ne.comment = "Black secures a completely winning endgame. White resigns."
    games.append(ge5)

    # Ex 4-6: von Holzhausen - Nimzowitsch, Hanover 1926
    he6 = {
        "Event": "Exploiting weaknesses - Exercise 4-6",
        "Site": "Hanover",
        "Date": "1926.??.??",
        "Round": "4.E06",
        "White": "Black to move",
        "Black": "W. von Holzhausen vs A. Nimzowitsch",
        "Result": "0-1",
        "FEN": "4r3/pp4pp/2knr3/2p5/2P1p3/4N3/PPK3PP/4RR2 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce6 = (
        "EXERCISE 4-6 (***)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win (3 points).\n\n"
        "Target: Provoke a second weakness on the kingside."
    )
    ge6 = create_game(he6, fen=he6["FEN"], comment=ce6, csl=["Gh2", "Gh3"], cal=["We6h6"])
    ne = ge6.add_main_variation(chess.Move.from_uci("e6h6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Attacking the h2-pawn and forcing White to compromise his kingside structure."
    ne = ne.add_main_variation(chess.Move.from_uci("h2h3"))
    ne = ne.add_main_variation(chess.Move.from_uci("h6g6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "A profound maneuver provokes a second weakness on the kingside (3 points)."
    ne = ne.add_main_variation(chess.Move.from_uci("e1e2"))
    ne = ne.add_main_variation(chess.Move.from_uci("a7a6"))
    ne = ne.add_main_variation(chess.Move.from_uci("f1f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b7b5"))
    ne = ne.add_main_variation(chess.Move.from_uci("b2b3"))
    ne = ne.add_main_variation(chess.Move.from_uci("g6g5"))
    ne = ne.add_main_variation(chess.Move.from_uci("g2g4"))
    ne.comment = "Now h3 is a permanent target."
    ne = ne.add_main_variation(chess.Move.from_uci("e8e5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c2c3"))
    ne = ne.add_main_variation(chess.Move.from_uci("a6a5"))
    ne = ne.add_main_variation(chess.Move.from_uci("e2f2"))
    ne = ne.add_main_variation(chess.Move.from_uci("a5a4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b3a4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b5c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4f8"))
    ne = ne.add_main_variation(chess.Move.from_uci("e5e7"))
    ne = ne.add_main_variation(chess.Move.from_uci("f8e8"))
    ne = ne.add_main_variation(chess.Move.from_uci("e7e8"))
    ne = ne.add_main_variation(chess.Move.from_uci("e3c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("d6c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("c3c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("e8a8"))
    ne = ne.add_main_variation(chess.Move.from_uci("f2f7"))
    ne = ne.add_main_variation(chess.Move.from_uci("a8a4"))
    ne = ne.add_main_variation(chess.Move.from_uci("c4b3"))
    ne = ne.add_main_variation(chess.Move.from_uci("a4b4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b3c3"))
    ne = ne.add_main_variation(chess.Move.from_uci("b4b7"))
    ne = ne.add_main_variation(chess.Move.from_uci("f7f5"))
    ne = ne.add_main_variation(chess.Move.from_uci("b7a7"))
    ne = ne.add_main_variation(chess.Move.from_uci("c3c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("a7a4"))
    ne = ne.add_main_variation(chess.Move.from_uci("c4b3"))
    ne = ne.add_main_variation(chess.Move.from_uci("a4d4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f5e5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c6d6"))
    ne = ne.add_main_variation(chess.Move.from_uci("e5e8"))
    ne = ne.add_main_variation(chess.Move.from_uci("d4d3"))
    ne = ne.add_main_variation(chess.Move.from_uci("b3c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("d3h3"))
    ne.comment = "White's remaining pawns are captured one by one. Black converts the win."
    games.append(ge6)

    # Ex 4-7: White vs Oushtati, Tunis 1979
    he7 = {
        "Event": "Exploiting weaknesses - Exercise 4-7",
        "Site": "Tunis",
        "Date": "1979.??.??",
        "Round": "4.E07",
        "White": "White to move",
        "Black": "Oushtati",
        "Result": "1-0",
        "FEN": "r3nrk1/pqn2pp1/1p2p2p/4P3/1P2N3/P4N2/2Q2PPP/2R1R1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce7 = (
        "EXERCISE 4-7 (**)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win (2 points).\n\n"
        "Target: Quietly strengthen the position and exploit the weak c6-square."
    )
    ge7 = create_game(he7, fen=he7["FEN"], comment=ce7, csl=["Gc6"], cal=["Wf3d4"])
    ne = ge7.add_main_variation(chess.Move.from_uci("f3d4"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Intending to occupy c6 with the knight to paralyze Black's position (2 points)."
    ne = ne.add_main_variation(chess.Move.from_uci("c7d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("g2g3"))
    ne = ne.add_main_variation(chess.Move.from_uci("g7g6"))
    ne = ne.add_main_variation(chess.Move.from_uci("e1e2"))
    ne = ne.add_main_variation(chess.Move.from_uci("e8g7"))
    ne = ne.add_main_variation(chess.Move.from_uci("e4d6"))
    ne = ne.add_main_variation(chess.Move.from_uci("b7e7"))
    ne = ne.add_main_variation(chess.Move.from_uci("d4c6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "The knight dominates the outpost on c6."
    ne = ne.add_main_variation(chess.Move.from_uci("e7g5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c1d1"))
    ne = ne.add_main_variation(chess.Move.from_uci("g7f5"))
    ne = ne.add_main_variation(chess.Move.from_uci("d6e4"))
    ne = ne.add_main_variation(chess.Move.from_uci("g5g4"))
    ne = ne.add_main_variation(chess.Move.from_uci("d1d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("g4e2"))
    ne = ne.add_main_variation(chess.Move.from_uci("c2e2"))
    ne = ne.add_main_variation(chess.Move.from_uci("e6d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("e4f6"))
    ne = ne.add_main_variation(chess.Move.from_uci("g8g7"))
    ne = ne.add_main_variation(chess.Move.from_uci("f6d5"))
    ne.comment = "White wins decisive material. Black resigns."
    games.append(ge7)

    # Ex 4-8: White vs Vallifuoco, Tunis 1979
    he8 = {
        "Event": "Exploiting weaknesses - Exercise 4-8",
        "Site": "Tunis",
        "Date": "1979.??.??",
        "Round": "4.E08",
        "White": "White to move",
        "Black": "G. Vallifuoco",
        "Result": "1-0",
        "FEN": "4b3/7p/3k2p1/p2pN1P1/P2P4/1Bb1PP2/5K2/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce8 = (
        "EXERCISE 4-8 (*)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win (1 point).\n\n"
        "Target: Reroute the knight to win the h7-pawn."
    )
    ge8 = create_game(he8, fen=he8["FEN"], comment=ce8, csl=["Gg4", "Gf6", "Rh7"], cal=["We5g4", "Wg4f6"])
    ne = ge8.add_main_variation(chess.Move.from_uci("e5g4"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "White reroutes the knight to f6 to pick off the h7-pawn (1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("e8f7"))
    ne = ne.add_main_variation(chess.Move.from_uci("g4f6"))
    ne.comment = "The h7-pawn falls and White's king easily infiltrates. Black resigns."
    games.append(ge8)

    # Ex 4-9: White vs Schneider, Gelsenkirchen 1999
    he9 = {
        "Event": "Exploiting weaknesses - Exercise 4-9",
        "Site": "Gelsenkirchen",
        "Date": "1999.??.??",
        "Round": "4.E09",
        "White": "White to move",
        "Black": "H. Schneider",
        "Result": "1-0",
        "FEN": "2rq1rk1/pp1n2pp/1np5/5p2/3P4/1PN1QBPP/P4P2/2RR2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce9 = (
        "EXERCISE 4-9 (*)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win a pawn by force (1 point).\n\n"
        "Target: Central breakthrough exploiting the weak c6-square."
    )
    ge9 = create_game(he9, fen=he9["FEN"], comment=ce9, csl=["Gd5"], cal=["Wd4d5"])
    ne = ge9.add_main_variation(chess.Move.from_uci("d4d5"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Winning a pawn almost by force (1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("c6d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c3d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c8c1"))
    ne = ne.add_main_variation(chess.Move.from_uci("d1c1"))
    ne = ne.add_main_variation(chess.Move.from_uci("g8h8"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5b6"))
    ne = ne.add_main_variation(chess.Move.from_uci("d7b6"))
    ne = ne.add_main_variation(chess.Move.from_uci("f3b7"))
    ne.comment = "White nets an extra pawn and dominates the open lines."
    games.append(ge9)

    # Ex 4-10: Vallifuoco - Black, Tunis 1979
    he10 = {
        "Event": "Exploiting weaknesses - Exercise 4-10",
        "Site": "Tunis",
        "Date": "1979.??.??",
        "Round": "4.E10",
        "White": "Black to move",
        "Black": "G. Vallifuoco",
        "Result": "0-1",
        "FEN": "2r3k1/p2nqppb/4p3/3pP1Pp/P6P/3PR3/2r1NPB1/R2Q2K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce10 = (
        "EXERCISE 4-10 (**)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win (2 points).\n\n"
        "Target: Activate the queen and attack the h4-pawn."
    )
    ge10 = create_game(he10, fen=he10["FEN"], comment=ce10, csl=["Gb4", "Gc4"], cal=["We7b4", "Wd7b6"])
    ne = ge10.add_main_variation(chess.Move.from_uci("e7b4"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Activating the queen and attacking the weakness on h4 (2 points)."
    ne = ne.add_main_variation(chess.Move.from_uci("d3d4"))
    ne = ne.add_main_variation(chess.Move.from_uci("d7b6"))
    ne.comment = "Targeting the weak c4-square."
    ne = ne.add_main_variation(chess.Move.from_uci("a4a5"))
    ne = ne.add_main_variation(chess.Move.from_uci("b6c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("e3g3"))
    ne = ne.add_main_variation(chess.Move.from_uci("h7g6"))
    ne = ne.add_main_variation(chess.Move.from_uci("e2f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("c4b2"))
    ne.comment = "The d4-pawn falls and Black secures complete control."
    ne = ne.add_main_variation(chess.Move.from_uci("d1e1"))
    ne = ne.add_main_variation(chess.Move.from_uci("b4d4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4g6"))
    ne = ne.add_main_variation(chess.Move.from_uci("f7g6"))
    ne = ne.add_main_variation(chess.Move.from_uci("g2h3"))
    ne = ne.add_main_variation(chess.Move.from_uci("c8c6"))
    ne = ne.add_main_variation(chess.Move.from_uci("e1e3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d4e3"))
    ne = ne.add_main_variation(chess.Move.from_uci("g3e3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5d4"))
    ne = ne.add_main_variation(chess.Move.from_uci("e3b3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d4d3"))
    ne = ne.add_main_variation(chess.Move.from_uci("a1a3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d3d2"))
    ne = ne.add_main_variation(chess.Move.from_uci("b3b8"))
    ne = ne.add_main_variation(chess.Move.from_uci("g8h7"))
    ne.comment = "The passed d-pawn queens. White resigns."
    games.append(ge10)

    # Ex 4-11: White vs Kuzovkin, Moscow 1980
    he11 = {
        "Event": "Exploiting weaknesses - Exercise 4-11",
        "Site": "Moscow",
        "Date": "1980.??.??",
        "Round": "4.E11",
        "White": "White to move",
        "Black": "Kuzovkin",
        "Result": "1-0",
        "FEN": "1rb2bk1/1q3p2/pp4rp/2pPp2Q/P1B1P1p1/2N4P/1P3PP1/3R1RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce11 = (
        "EXERCISE 4-11 (**)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win (2 points).\n\n"
        "Target: Unleash tactical pressure on the pin and passed pawn."
    )
    ge11 = create_game(he11, fen=he11["FEN"], comment=ce11, csl=["Gd6"], cal=["Wd5d6", "Wh5g6"])
    ne = ge11.add_main_variation(chess.Move.from_uci("d5d6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Threatening to break through on g6 with check (1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("g6g5"))
    ne = ne.add_main_variation(chess.Move.from_uci("h5f7"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne = ne.add_main_variation(chess.Move.from_uci("b7f7"))
    ne = ne.add_main_variation(chess.Move.from_uci("c4f7"))
    ne = ne.add_main_variation(chess.Move.from_uci("g8f7"))
    ne = ne.add_main_variation(chess.Move.from_uci("d6d7"))
    ne = ne.add_main_variation(chess.Move.from_uci("c8d7"))
    ne = ne.add_main_variation(chess.Move.from_uci("d1d7"))
    ne = ne.add_main_variation(chess.Move.from_uci("f7e6"))
    ne = ne.add_main_variation(chess.Move.from_uci("d7a7"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "White emerges with a decisive rook invasion and passed pawns (another 1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("g4h3"))
    ne = ne.add_main_variation(chess.Move.from_uci("g2g3"))
    ne = ne.add_main_variation(chess.Move.from_uci("c5c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("g1h2"))
    ne = ne.add_main_variation(chess.Move.from_uci("f8c5"))
    ne = ne.add_main_variation(chess.Move.from_uci("h2h3"))
    ne = ne.add_main_variation(chess.Move.from_uci("b8g8"))
    ne = ne.add_main_variation(chess.Move.from_uci("a7a6"))
    ne = ne.add_main_variation(chess.Move.from_uci("h6h5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c3d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("h5h4"))
    ne = ne.add_main_variation(chess.Move.from_uci("h3h4"))
    ne = ne.add_main_variation(chess.Move.from_uci("g5g7"))
    ne = ne.add_main_variation(chess.Move.from_uci("h4h3"))
    ne = ne.add_main_variation(chess.Move.from_uci("g8h8"))
    ne = ne.add_main_variation(chess.Move.from_uci("h3g2"))
    ne = ne.add_main_variation(chess.Move.from_uci("h8h7"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5b6"))
    ne = ne.add_main_variation(chess.Move.from_uci("h7h2"))
    ne = ne.add_main_variation(chess.Move.from_uci("g2f3"))
    ne = ne.add_main_variation(chess.Move.from_uci("g7f7"))
    ne = ne.add_main_variation(chess.Move.from_uci("f3e2"))
    ne = ne.add_main_variation(chess.Move.from_uci("c5f2"))
    ne = ne.add_main_variation(chess.Move.from_uci("b6d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("e6d7"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5f6"))
    ne = ne.add_main_variation(chess.Move.from_uci("f7f6"))
    ne = ne.add_main_variation(chess.Move.from_uci("a6f6"))
    ne = ne.add_main_variation(chess.Move.from_uci("f2g3"))
    ne = ne.add_main_variation(chess.Move.from_uci("e2f3"))
    ne = ne.add_main_variation(chess.Move.from_uci("g3f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f6b6"))
    ne.comment = "White is totally winning. Black resigns."
    games.append(ge11)

    # Ex 4-12: Flohr - Capablanca, Nottingham 1936
    he12 = {
        "Event": "Exploiting weaknesses - Exercise 4-12",
        "Site": "Nottingham",
        "Date": "1936.??.??",
        "Round": "4.E12",
        "White": "White to move",
        "Black": "S. Flohr vs J.R. Capablanca",
        "Result": "1-0",
        "FEN": "2q3k1/2r2pp1/bp3r1p/2np4/p2N4/P3P1Q1/1P3PPP/1BRR2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises"
    }
    ce12 = (
        "EXERCISE 4-12 (**)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and gain a clear advantage (2 points).\n\n"
        "Target: Exploit Black's isolated d5-pawn and vulnerable king position."
    )
    ge12 = create_game(he12, fen=he12["FEN"], comment=ce12, csl=["Gf5"], cal=["Wd4f5"])
    ne = ge12.add_main_variation(chess.Move.from_uci("d4f5"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "A decisive outpost jump exploiting the vulnerable g7 and h6 squares (2 points)."
    # Sidelines
    ne_rxf5 = ne.add_variation(chess.Move.from_uci("f6f5"))
    ne_rxf5.comment = "If Black sacrifices the exchange."
    ne_rxf5_2 = ne_rxf5.add_main_variation(chess.Move.from_uci("b1f5"))
    ne_rxf5_3 = ne_rxf5_2.add_main_variation(chess.Move.from_uci("c8f5"))
    ne_rxf5_4 = ne_rxf5_3.add_main_variation(chess.Move.from_uci("g3c7"))
    ne_rxf5_4.comment = "White wins easily."
    # Main 1... Rg6 2. Nd6!
    ne = ne.add_main_variation(chess.Move.from_uci("f6g6"))
    ne = ne.add_main_variation(chess.Move.from_uci("f5d6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Deflecting the queen and rook."
    ne = ne.add_main_variation(chess.Move.from_uci("g6g3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d6c8"))
    ne = ne.add_main_variation(chess.Move.from_uci("g3g2"))
    ne = ne.add_main_variation(chess.Move.from_uci("g1g2"))
    ne = ne.add_main_variation(chess.Move.from_uci("c7c8"))
    ne = ne.add_main_variation(chess.Move.from_uci("b1a2"))
    ne = ne.add_main_variation(chess.Move.from_uci("c8c6"))
    ne = ne.add_main_variation(chess.Move.from_uci("a2d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c6g6"))
    ne = ne.add_main_variation(chess.Move.from_uci("g2h1"))
    ne = ne.add_main_variation(chess.Move.from_uci("c5d3"))
    ne = ne.add_main_variation(chess.Move.from_uci("c1c2"))
    ne = ne.add_main_variation(chess.Move.from_uci("g6d6"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5f3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d6f6"))
    ne = ne.add_main_variation(chess.Move.from_uci("f3e4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f6d6"))
    ne = ne.add_main_variation(chess.Move.from_uci("e4d3"))
    ne = ne.add_main_variation(chess.Move.from_uci("a6d3"))
    ne = ne.add_main_variation(chess.Move.from_uci("f2f3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d3c2"))
    ne = ne.add_main_variation(chess.Move.from_uci("d1d6"))
    ne = ne.add_main_variation(chess.Move.from_uci("b6b5"))
    ne = ne.add_main_variation(chess.Move.from_uci("h1g2"))
    ne = ne.add_main_variation(chess.Move.from_uci("c2b3"))
    ne = ne.add_main_variation(chess.Move.from_uci("d6b6"))
    ne = ne.add_main_variation(chess.Move.from_uci("b3c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("g2g3"))
    ne = ne.add_main_variation(chess.Move.from_uci("g8f8"))
    ne = ne.add_main_variation(chess.Move.from_uci("g3f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f8e7"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4e5"))
    ne = ne.add_main_variation(chess.Move.from_uci("c4e2"))
    ne = ne.add_main_variation(chess.Move.from_uci("f3f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("e2c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("b6b7"))
    ne = ne.add_main_variation(chess.Move.from_uci("e7f8"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4f5"))
    ne = ne.add_main_variation(chess.Move.from_uci("f7f6"))
    ne = ne.add_main_variation(chess.Move.from_uci("e5f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("h6h5"))
    ne = ne.add_main_variation(chess.Move.from_uci("e3e4"))
    ne = ne.add_main_variation(chess.Move.from_uci("c4e2"))
    ne = ne.add_main_variation(chess.Move.from_uci("e4e5"))
    ne = ne.add_main_variation(chess.Move.from_uci("f6e5"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4e5"))
    ne = ne.add_main_variation(chess.Move.from_uci("e2c4"))
    ne = ne.add_main_variation(chess.Move.from_uci("e5f4"))
    ne = ne.add_main_variation(chess.Move.from_uci("h5h4"))
    ne = ne.add_main_variation(chess.Move.from_uci("f4g5"))
    ne.comment = "White collects all kingside pawns. Black resigns."
    games.append(ge12)

    # -------------------------------------------------------------
    # 3. LICHESS PRACTICE EXERCISES (24 games)
    # -------------------------------------------------------------
    lic_games = process_lichess_exercises(lic_json, chapter_num=4, chapter_title="Exploiting weaknesses")
    games.extend(lic_games)

    print(f"Total games synthesized: {len(games)} (Theory: 5, Book Ex: 12, Lichess: {len(lic_games)})")

    with open(out_pgn, "w", encoding="utf-8") as f:
        for idx, g in enumerate(games):
            exporter = chess.pgn.FileExporter(f)
            g.accept(exporter)
            if idx < len(games) - 1:
                f.write("\n\n\n")

    print(f"Wrote master chapter PGN to {out_pgn}")

if __name__ == "__main__":
    build_ch04_pgn()
