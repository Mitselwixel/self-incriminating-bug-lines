import os

# The joke escalates in three self-inflicted steps; the last one is the turn.
STEPS = (
    "Email app lost my message after I archived it",
    "deleted the archive",
    "then emptied the trash to be thorough",
)
LINE = ", ".join(STEPS)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
