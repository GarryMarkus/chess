import os
import sys
import subprocess

print("=== CHECKING LAYOUT ON ALL 20 COMPILED PDF BOOKLETS ===")

pdf_files = []
for root, dirs, files in os.walk('chapters'):
    for f in files:
        if f.endswith('.pdf'):
            pdf_files.append(os.path.join(root, f))

pdf_files.sort()
print(f"Total PDF booklets found: {len(pdf_files)}")

check_script = os.path.join('tools', 'check_layout.py')

all_passed = True
results = []

for pdf_path in pdf_files:
    log_path = pdf_path.replace('.pdf', '.log')
    if not os.path.exists(log_path):
        print(f"[MISSING LOG] {log_path} not found!")
        all_passed = False
        continue

    res = subprocess.run([sys.executable, check_script, pdf_path, log_path], capture_output=True, text=True)
    rel_pdf = os.path.relpath(pdf_path, '.')
    if res.returncode == 0:
        results.append((rel_pdf, "PASS"))
        print(f"[PASS] {rel_pdf}")
    else:
        results.append((rel_pdf, "FAIL"))
        print(f"[FAIL] {rel_pdf}")
        print(res.stdout)
        all_passed = False

print("\n=== SUMMARY ===")
print(f"Passed: {sum(1 for r in results if r[1] == 'PASS')} / {len(results)}")
if all_passed:
    print("ALL 20 PDF BOOKLETS PASSED THE LAYOUT CHECK WITH 0 BOX ERRORS!")
else:
    print("SOME BOOKLETS FAILED LAYOUT CHECK!")
    sys.exit(1)
