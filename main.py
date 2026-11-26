"""When I Lost My Job: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'The Best Advice I Ever Got' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 146 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = "When I lost my job and told Maya I was finished, she just said, 'Then start over tomorrow, but start over,' and I have been doing that ever since."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
