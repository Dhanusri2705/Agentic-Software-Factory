
"""Test the source-code extraction module."""

from pathlib import Path

from core.code_extractor import extract_files


# Path to the Developer Agent's generated implementation.
ARTIFACT_PATH = Path(
    "artifacts/run_20261203_214303/03_implementation.md"
)


def main():
    print("=" * 60)
    print("DEVELOPER AGENT - CODE EXTRACTION TEST")
    print("=" * 60)

    # Check whether the implementation artifact exists.
    if not ARTIFACT_PATH.exists():
        print("\nImplementation artifact not found!")
        print(f"Expected location: {ARTIFACT_PATH}")
        return

    # Read the generated implementation.
    content = ARTIFACT_PATH.read_text(encoding="utf-8")

    # Extract source files from Markdown.
    extracted_files = extract_files(content)

    print(f"\nFiles extracted: {len(extracted_files)}")

    # Display extracted filenames and code lengths.
    for filename, code in extracted_files.items():
        print(f"\n[EXTRACTED] {filename}")
        print(f"Code length: {len(code)} characters")

    # Display final result.
    if extracted_files:
        print("\n" + "=" * 60)
        print("CODE EXTRACTION SUCCESSFUL!")
        print("=" * 60)
    else:
        print("\nNo source files extracted.")
        print("We may need to adjust the extraction format.")


if __name__ == "__main__":
    main()
