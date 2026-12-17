import json
import chess
import collections

with open("tools/piece_templates/clusters_labeled.json", "r") as f:
    clusters = json.load(f)
    
# Map each square to a label
board_squares = collections.defaultdict(dict)

for c in clusters:
    label = c.get("label", "_")
    for sq in c["squares"]:
        board_id = sq["board"]
        # sq["row"] and sq["col"]
        # 0 <= r <= 7, 0 <= c <= 7
        board_squares[board_id][(sq["row"], sq["col"])] = label
        
def build_fen(squares_dict):
    fen_rows = []
    for r in range(8):
        empty_count = 0
        row_str = ""
        for c in range(8):
            piece = squares_dict.get((r, c), "_")
            if piece == "_":
                empty_count += 1
            else:
                if empty_count > 0:
                    row_str += str(empty_count)
                    empty_count = 0
                row_str += piece
        if empty_count > 0:
            row_str += str(empty_count)
        fen_rows.append(row_str)
    return "/".join(fen_rows) + " w - - 0 1"

board_map = {
    "page_9_board_0": "1-1",
    "page_9_board_1": "1-2",
    "page_10_board_0": "1-3",
    "page_10_board_1": "1-4",
    "page_10_board_2": "1-5",
    "page_11_board_0": "1-6",
    "page_11_board_1": "1-7",
    "page_11_board_2": "1-8",
    "page_12_board_0": "1-9",
    "page_12_board_1": "1-10",
    "page_12_board_2": "1-11",
    "page_13_board_0": "1-12",
    "page_13_board_1": "1-13",
    "page_14_board_0": "ex1-1",
    "page_14_board_1": "ex1-2",
    "page_14_board_2": "ex1-3",
    "page_14_board_3": "ex1-4",
    "page_14_board_4": "ex1-5",
    "page_14_board_5": "ex1-6",
    "page_15_board_0": "ex1-7",
    "page_15_board_1": "ex1-8",
    "page_15_board_2": "ex1-9",
    "page_15_board_3": "ex1-10",
    "page_15_board_4": "ex1-11",
    "page_15_board_5": "ex1-12",
}

with open("diagrams.json", "r") as f:
    ground_truth = json.load(f)

for b_id, mapping in board_map.items():
    if b_id not in board_squares:
        continue
    
    generated_fen = build_fen(board_squares[b_id])
    gt_fen = ground_truth[mapping]["fen"].split()[0] + " w - - 0 1"
    
    if generated_fen != gt_fen:
        print(f"DIFF {mapping}:")
        print(f"  CV: {generated_fen}")
        print(f"  GT: {gt_fen}")
        
