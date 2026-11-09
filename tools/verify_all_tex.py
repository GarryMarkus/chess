import os
import re

print("=== DETAILED VERIFICATION OF ALL 20 LATEX BOOKLETS ===")

tex_files = []
for root, dirs, files in os.walk('chapters'):
    for f in files:
        if f.endswith('.tex'):
            tex_files.append(os.path.join(root, f))

tex_files.sort()

issues_found = []

for tf in tex_files:
    rel_path = os.path.relpath(tf, '.')
    with open(tf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # 1. Titlepage check
    titlepage_match = re.search(r'\\begin\{titlepage\}(.*?)\\end\{titlepage\}', content, re.DOTALL)
    if not titlepage_match:
        issues_found.append(f"{rel_path}: Missing titlepage environment!")
    else:
        tp = titlepage_match.group(1)
        if "Garry Markus" not in tp:
            issues_found.append(f"{rel_path}: Titlepage does not contain 'Garry Markus'!")
        if any(a in tp for a in ("Yusupov", "Lakdawala", "Chernev", "Irving", "Giannatos", "Logical Chess")):
            issues_found.append(f"{rel_path}: Titlepage contains original author or book name!")

    # 2. Forbidden filler in Book Exercises
    if "Test your understanding of the strategic concepts and critical calculation points" in content:
        issues_found.append(f"{rel_path}: Contains forbidden filler sentence in Book Exercises!")

    # 3. Unescaped '#' in text
    lines = content.split('\n')
    for line_num, line in enumerate(lines, 1):
        unescaped = [m.start() for m in re.finditer(r'(?<!\\)#', line)]
        comment_pos = line.find('%')
        for pos in unescaped:
            if comment_pos != -1 and pos > comment_pos:
                continue
            if pos + 1 < len(line) and line[pos+1].isdigit():
                continue # macro arg #1
            issues_found.append(f"{rel_path}:{line_num}: Unescaped '#' -> {line.strip()[:60]}")
            break

    # 4. Check diagram file existence
    diagram_refs = re.findall(r'\\includegraphics(?:\[.*?\])?\{(.*?)\}', content)
    tf_dir = os.path.dirname(tf)
    for dref in diagram_refs:
        if "#" in dref: continue # macro template definition
        # Resolve path relative to tex file
        dpath = os.path.normpath(os.path.join(tf_dir, dref))
        if not os.path.exists(dpath):
            issues_found.append(f"{rel_path}: Missing diagram image file: {dref} (resolved: {dpath})")

    # 5. Check for author names in prose (excluding game headers like "A. Yusupov -- M. Holzhauer" or "A. Nimzowitsch")
    # Scan for sentences like "Yusupov writes" or "Lakdawala suggests"
    for line_num, line in enumerate(lines, 1):
        if line.strip().startswith('%'): continue
        # ignore game headers like \textbf{A. Yusupov -- ...} or [White "A. Yusupov"]
        if " -- " in line or " - " in line and ("Yusupov" in line or "Lakdawala" in line):
            continue
        if re.search(r'\b(Yusupov|Lakdawala)\b', line, re.IGNORECASE):
            # check if it's in a game title or note
            issues_found.append(f"{rel_path}:{line_num}: Mention of author name in prose: {line.strip()[:70]}")

print(f"Total issues found: {len(issues_found)}")
for iss in issues_found:
    print(f"  [ISSUE] {iss}")

if len(issues_found) == 0:
    print("\nALL 20 LATEX BOOKLETS PASSED CONSISTENCY & FORMATTING CHECKS PERFECTLY!")
