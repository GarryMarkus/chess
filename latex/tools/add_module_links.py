"""Add each module's website link to the last page of all chess LaTeX files and recompile."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = ROOT / "latex" / "templates"
CHAPTERS = ROOT / "latex" / "chapters"
SITE_URL = "https://chess.garrymarkus.xyz"

# Keep in sync with src/lib/curriculum.js CURRICULUM_BLUEPRINT
CATALOG_TO_COURSE = {
    "giannatos_workbook": "core-tactical-motifs",
    "basic_endings": "essential-endgame-studies",
    "chernev_logical_chess": "move-by-move-master-games",
    "yusupov_fundamentals_1": "structured-fundamentals-1",
    "ramesh_improve_your_chess": "deep-calculation-training",
}

MARKER = "% website-module-link"
HYPERREF_LINE = r"\usepackage[hidelinks]{hyperref}"
AUX_EXTS = (".aux", ".log", ".toc", ".out", ".fls", ".fdb_latexmk", ".synctex.gz", ".xdv")


def to_public_module_id(raw_catalog_id: str, disk_module_id: str) -> str:
    if raw_catalog_id == "basic_endings" and disk_module_id == "Basic_Endings_For_Beginners":
        return "Essential_Endgame_Positions"
    return disk_module_id


def module_url_for_tex(tex_path: Path) -> str:
    rel = tex_path.relative_to(CHAPTERS)
    raw_catalog_id = rel.parts[0]
    disk_module_id = rel.parts[1]
    course_id = CATALOG_TO_COURSE[raw_catalog_id]
    public_mod = to_public_module_id(raw_catalog_id, disk_module_id)
    return f"{SITE_URL}/courses/{course_id}/{public_mod}/"


def patch_tex(tex_path: Path) -> bool:
    """Ensure hyperref is loaded and a clean module URL footer sits on the last page."""
    text = tex_path.read_text(encoding="utf-8")
    url = module_url_for_tex(tex_path)
    original = text

    if r"\usepackage" in text and "hyperref" not in text:
        # Load hyperref right before \begin{document} so package ordering stays safe
        text = re.sub(
            r"(\\begin\{document\})",
            lambda m: f"{HYPERREF_LINE}\n{m.group(1)}",
            text,
            count=1,
        )

    footer_block = (
        f"\n{MARKER}\n"
        r"\vfill" "\n"
        r"\begin{center}" "\n"
        r"{\color{black!25}\rule{0.58\textwidth}{0.4pt}}\par" "\n"
        r"\vspace{4pt}" "\n"
        rf"{{\small\textbf{{Online Module}}\par}}" "\n"
        r"\vspace{1pt}" "\n"
        rf"{{\footnotesize\href{{{url}}}{{\url{{{url}}}}}\par}}" "\n"
        r"\end{center}" "\n"
    )

    if MARKER in text:
        # Replace existing marker block up to \end{document}
        text = re.sub(
            rf"\n?{re.escape(MARKER)}[\s\S]*?(?=\\end\{{document\}})",
            lambda _: footer_block + "\n",
            text,
            count=1,
        )
    else:
        # Avoid creating an extra blank page if the file ends with a trailing \clearpage
        text = re.sub(
            r"\s*\\clearpage\s*\\end\{document\}",
            lambda _: f"\n{footer_block}\n\\clearpage\n\\end{{document}}",
            text,
            count=1,
        )
        if MARKER not in text:
            text = re.sub(
                r"\s*\\end\{document\}",
                lambda _: f"\n{footer_block}\n\\end{{document}}",
                text,
                count=1,
            )

    if text != original:
        tex_path.write_text(text, encoding="utf-8")
        return True
    return False


def compile_tex(tex_path: Path) -> tuple[str, int, str]:
    env = os.environ.copy()
    existing = env.get("TEXINPUTS", "")
    sep = ";" if os.name == "nt" else ":"
    env["TEXINPUTS"] = f"{TEMPLATES}{sep}{existing}"

    cmd = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex_path.name]
    for pass_num in (1, 2):
        res = subprocess.run(
            cmd,
            cwd=tex_path.parent,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if res.returncode != 0:
            tail = "\n".join(res.stdout.splitlines()[-25:])
            return (str(tex_path.relative_to(ROOT)), pass_num, tail)

    for ext in AUX_EXTS:
        aux = tex_path.with_suffix(ext)
        if aux.exists():
            aux.unlink()
    return (str(tex_path.relative_to(ROOT)), 0, "")


def main(argv: list[str]) -> int:
    patch_only = "--patch-only" in argv
    compile_only = "--compile-only" in argv
    filters = [a for a in argv if a not in ("--patch-only", "--compile-only", "--all")]

    tex_files = sorted(CHAPTERS.rglob("*.tex"))
    if filters:
        lowered = [f.lower() for f in filters]
        tex_files = [p for p in tex_files if any(f in p.as_posix().lower() for f in lowered)]

    if not compile_only:
        changed = sum(patch_tex(p) for p in tex_files)
        print(f"Patched {changed}/{len(tex_files)} chess .tex files.")

    if patch_only:
        return 0

    if not shutil.which("xelatex"):
        raise RuntimeError("xelatex not found on PATH.")

    workers = max(2, min(4, os.cpu_count() or 2))
    print(f"Compiling {len(tex_files)} chess PDFs with {workers} workers...")
    failures: list[tuple[str, int, str]] = []
    done = 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(compile_tex, p): p for p in tex_files}
        for fut in as_completed(futures):
            rel, code, msg = fut.result()
            done += 1
            if code != 0:
                failures.append((rel, code, msg))
                print(f"FAIL [{done}/{len(tex_files)}] {rel} (pass {code})")
            elif done % 10 == 0 or done == len(tex_files):
                print(f"OK [{done}/{len(tex_files)}] {rel}")

    if failures:
        for rel, code, msg in failures[:5]:
            print(f"\n--- {rel} (pass {code}) ---\n{msg}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
