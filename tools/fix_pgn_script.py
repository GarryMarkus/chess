import re

with open('tools/pgn_lakdawala_london_system_ch01.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Add step helper definition near imports
step_def = """
def step(san, comment="", cal=None, csl=None, nags=None):
    return {"san": san, "comment": comment, "cal": cal, "csl": csl, "nags": nags}
"""

if "def step(" not in content:
    content = content.replace("from pgn_utils import (", step_def + "\nfrom pgn_utils import (", 1)

# In m2_list, m3_list, etc., replace ('move', ...) or ("move", ...) with step("move", ...)
# Pattern: \(\s*("[\w\+#=-]+"|'[\w\+#=-]+')\s*,
def replace_item(match):
    return 'step(' + match.group(1) + ','

content = re.sub(r'\(\s*("[a-zA-Z0-9\+#=-]+"\s*,)', replace_item, content)

# Also update the loop in each model game:
# for san, comm in m..._list:
#   n..., _ = add_san_move(n..., b..., san, comment=comm)
# replace with:
# for it in m..._list:
#   n..., _ = add_san_move(n..., b..., it["san"], comment=it.get("comment", ""), cal=it.get("cal"), csl=it.get("csl"), nags=it.get("nags"))

pattern_loop = r'for san, comm in (m\d+_list):\s+([a-z0-9_]+), _ = add_san_move\(\2, ([a-z0-9_]+), san, comment=comm\)'

def replace_loop(match):
    list_name = match.group(1)
    node_name = match.group(2)
    board_name = match.group(3)
    return (
        f'for it in {list_name}:\n'
        f'        {node_name}, _ = add_san_move({node_name}, {board_name}, it["san"], comment=it.get("comment", ""), cal=it.get("cal"), csl=it.get("csl"), nags=it.get("nags"))'
    )

content = re.sub(pattern_loop, replace_loop, content)

with open('tools/pgn_lakdawala_london_system_ch01.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated tools/pgn_lakdawala_london_system_ch01.py successfully.")
