import os
import sys
import subprocess

def build_and_check(tex_file):
    # Set TEXINPUTS so it can find templates/chess_macros.sty
    env = os.environ.copy()
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    templates_dir = os.path.join(base_dir, 'templates')
    
    # In Windows, TEXINPUTS separates paths with ;
    texinputs = env.get('TEXINPUTS', '')
    env['TEXINPUTS'] = f".;{templates_dir};{texinputs}"
    
    # We need to run xelatex twice for table of contents
    print(f"Building {tex_file}...")
    
    work_dir = os.path.dirname(os.path.abspath(tex_file))
    file_name = os.path.basename(tex_file)
    
    for _ in range(2):
        res = subprocess.run(["xelatex", "-interaction=nonstopmode", file_name], cwd=work_dir, env=env, capture_output=True, text=True)
        if res.returncode != 0:
            print(f"xelatex error! Check the log.")
            # print(res.stdout[-1000:])
            # break # continue anyway, latex often fails on minor things but produces pdf
            
    pdf_file = os.path.join(work_dir, file_name.replace('.tex', '.pdf'))
    log_file = os.path.join(work_dir, file_name.replace('.tex', '.log'))
    
    if os.path.exists(pdf_file) and os.path.exists(log_file):
        print(f"Running layout check on {pdf_file}...")
        check_script = os.path.join(os.path.dirname(__file__), 'check_layout.py')
        res = subprocess.run([sys.executable, check_script, pdf_file, log_file], cwd=work_dir, text=True)
        if res.returncode == 0:
            print("Layout check passed.")
        else:
            print("Layout check failed.")
    else:
        print("Build failed, PDF or LOG not found.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python build.py <path_to_tex>")
        sys.exit(1)
    build_and_check(sys.argv[1])
