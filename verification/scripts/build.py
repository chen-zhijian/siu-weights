"""Compile the manuscript into build/main.pdf using pdfLaTeX and Python 3."""

from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "papers" / "src" / "main.tex"
BUILD = ROOT / "build"


def main():
    BUILD.mkdir(exist_ok=True)
    command = [
        "pdflatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-file-line-error",
        "-no-shell-escape",
        f"-output-directory={BUILD}",
        SOURCE.name,
    ]
    for pass_number in range(1, 4):
        print(f"pdfLaTeX pass {pass_number}/3", flush=True)
        subprocess.run(command, cwd=SOURCE.parent, check=True)

    log = (BUILD / "main.log").read_text(encoding="utf-8", errors="replace")
    warnings = re.findall(
        r"^.*(?:undefined references|undefined citations|multiply.defined labels|"
        r"Label\(s\) may have changed|Rerun to get (?:cross-references|outlines) right|"
        r"(?:Reference|Citation) [^\n]*undefined|Missing character:).*$",
        log,
        flags=re.MULTILINE | re.IGNORECASE,
    )
    if warnings:
        raise SystemExit("\n".join(warnings))
    print(f"Built {BUILD / 'main.pdf'}")


if __name__ == "__main__":
    main()
