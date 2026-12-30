"""Write the bus's one-sentence excuse to entry.txt."""

import os

ENTRY = (
    "Sorry, I saw you waving, but the passenger who yanked my bell cord "
    "three stops early had finally sat down and I was not risking him "
    "standing up to pull it again."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    assert ENTRY.count(".") == 1
    assert ENTRY.endswith(".")

    output_dir = os.environ.get("MAKEFUN_OUTPUT") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
