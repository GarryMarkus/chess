import json
import chess
import collections

# Map our internal board IDs to diagrams.json keys
# We extracted pages 8 to 14 (which is physical 9 to 15).
# page 9: boards 0, 1 -> 1-1, 1-2
# page 10: boards 0, 1, 2 -> 1-3, 1-4, 1-5
# page 11: boards 0, 1, 2 -> 1-6, 1-7, 1-8
# page 12: boards 0, 1, 2 -> 1-9, 1-10, 1-11
# page 13: boards 0, 1 -> 1-12, 1-13
# page 14: boards 0, 1, 2, 3, 4, 5 -> ex1-1 .. ex1-6
# page 15: boards 0, 1, 2, 3, 4, 5 -> ex1-7 .. ex1-12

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

with open("tools/piece_templates/clusters.json", "r") as f:
    clusters = json.load(f)
    
template_labels = {}
mismatches = 0
total = 0

for c in clusters:
    labels_voted = collections.Counter()
    for sq in c["squares"]:
        board_id = sq["board"]
        if board_id not in board_map:
            continue
            
        gt_key = board_map[board_id]
        if gt_key not in ground_truth:
            continue
            
        fen = ground_truth[gt_key]["fen"].split()[0]
        board = chess.Board(fen)
        
        # sq["row"] is 0 to 7 from top to bottom
        # sq["col"] is 0 to 7 from left to right
        # python-chess square: a1 is 0, h8 is 63
        rank = 7 - sq["row"]
        file = sq["col"]
        square_idx = chess.square(file, rank)
        
        piece = board.piece_at(square_idx)
        if piece is None:
            char = "_"
        else:
            char = piece.symbol()
            
        labels_voted[char] += 1
        
    if len(labels_voted) > 0:
        most_common, count = labels_voted.most_common(1)[0]
        c["label"] = most_common
        template_labels[c["id"]] = most_common
        
        # Check purity
        for k, v in labels_voted.items():
            if k != most_common:
                print(f"Cluster {c['id']} mixed: {labels_voted}")
                mismatches += v
            total += v
            
with open("tools/piece_templates/clusters_labeled.json", "w") as f:
    json.dump(clusters, f, indent=4)
    
print(f"Total squares checked: {total}")
print(f"Mismatches (errors in ground truth or clustering): {mismatches}")
