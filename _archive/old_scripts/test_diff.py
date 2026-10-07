import json
with open("diagrams.json", "r") as f:
    gt_fens = json.load(f)
with open("tools/extracted_fens.json", "r") as f:
    extracted_fens = json.load(f)

for k in gt_fens:
    gt = gt_fens[k]["fen"]
    ext = extracted_fens.get(k, "")
    if gt != ext:
        print(f"{k}:")
        print(f"  GT: {gt}")
        print(f"  EX: {ext}")
        break
