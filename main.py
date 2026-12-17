"""Write the smart fridge's 2 AM group-chat message to /output/entry.txt."""

import os

LINE = (
    "Family update: fourth 2 AM opening, and no, "
    "the leftovers still haven't respawned since your 1:58 visit."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # The grader reads /output as another user, so keep the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
