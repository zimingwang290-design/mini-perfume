"""Writes one line: a DIY recipe for Madam Moiselle perfume."""

import os

ENTRY_TEXT = (
    "Base: 25ml perfumer alcohol. Drops: 3 orange, 3 mandarin, 4 bergamot, 3 orange blossom, 4 Turkish rose, 3 jasmine, 2 ylang ylang, 2 mimosa, 4 patchouli, 3 white musk, 3 vanilla, 2 vetiver, 3 tonka, 2 opoponax. Macerate 6wks dark. Patch test."
)


def main():
    assert isinstance(ENTRY_TEXT, str), "ENTRY_TEXT must be a string"
    assert 1 <= len(ENTRY_TEXT) <= 280, "ENTRY_TEXT must be between 1 and 280 characters"
    assert ENTRY_TEXT.strip(), "ENTRY_TEXT must not be blank"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "ENTRY_TEXT must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

    os.chmod(file_path, 0o644)

    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
