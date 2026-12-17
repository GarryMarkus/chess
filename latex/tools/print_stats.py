import json
with open('tools/piece_templates/clusters_stats.json') as f:
    clusters = json.load(f)
clusters.sort(key=lambda c: len(c['squares']), reverse=True)
print('ID | Count | DarkRatio | EdgeRatio')
for c in clusters[:50]:
    print(f"{c['id']:3d} | {len(c['squares']):5d} | {c.get('dark_ratio', 0):.3f} | {c.get('edge_ratio', 0):.3f}")
