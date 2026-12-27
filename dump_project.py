import argparse
import subprocess
import sys
from pathlib import Path

IGNORE_DIRS = {
    ".git",
    ".idea",
}

IGNORE_FILES = {
    "dump_project.py",
    "excalidraw.json",
    ".env",
}

INCLUDE_EXTENSIONS = {
    ".py",
    ".html",
    ".sql",
    ".json", ".yaml", ".yml",
    ".conf",
    ".md", ".txt",
    ".http",
    ".lua",
}

INCLUDE_NAMES = {
    "Dockerfile",
    "Makefile",
    ".gitignore",
    ".dockerignore",
}


def should_include(path: Path) -> bool:
    if path.name in IGNORE_FILES:
        return False

    if path.name in INCLUDE_NAMES:
        return True

    return path.suffix.lower() in INCLUDE_EXTENSIONS


def collect_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue

        relative = path.relative_to(root)

        if any(part in IGNORE_DIRS for part in relative.parts):
            continue

        if should_include(path):
            yield path


def main():
    parser = argparse.ArgumentParser(
        description="Print project files in an LLM-friendly format."
    )
    parser.add_argument(
        "root",
        nargs="?",
        default=".",
        help="Project root directory (default: current directory)",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Write output to a file instead of stdout",
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()

    if not root.is_dir():
        parser.error(f"Not a directory: {root}")

    output = open(args.output, "w", encoding="utf-8") if args.output else None

    try:
        stream = output if output else sys.stdout

        # Print project structure first
        result = subprocess.run(
            [
                "tree",
                "-a",
                "-I",
                "|".join(IGNORE_DIRS | IGNORE_FILES),
                str(root),
            ],
            capture_output=True,
            text=True,
            check=False,
        )

        stream.write("# Project structure\n")
        stream.write(result.stdout)
        stream.write("\n\n")

        # Print included file contents
        for path in collect_files(root):
            relative = path.relative_to(root).as_posix()

            try:
                content = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue

            stream.write(f"#'{relative}'\n")
            stream.write(content)

            if not content.endswith("\n"):
                stream.write("\n")

            stream.write("\n")

    finally:
        if output:
            output.close()


if __name__ == "__main__":
    main()
