import argparse
from pathlib import Path

from pdf2image import convert_from_path


def convert_pdfs(directory: str) -> None:
    target_dir = Path(directory)
    if not target_dir.exists() or not target_dir.is_dir():
        print(f"Error: Directory '{directory}' does not exist or is not a directory.")
        return

    # Find all PDF files in the directory
    pdf_files = list(target_dir.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in '{directory}'.")
        return

    print(f"Found {len(pdf_files)} PDF files. Starting conversion...")

    for pdf_file in pdf_files:
        print(f"Processing: {pdf_file.name}")

        # Create output directory based on PDF filename
        output_dir = target_dir / pdf_file.stem
        output_dir.mkdir(exist_ok=True)

        try:
            # Convert PDF to images
            images = convert_from_path(str(pdf_file))

            for i, image in enumerate(images):
                # Save each page as an image
                image_path = output_dir / f"{pdf_file.stem}_page_{i + 1}.png"
                image.save(image_path, "PNG")
                print(f"  Saved: {image_path.name}")

        except Exception as e:
            print(f"  Error converting {pdf_file.name}: {e}")

    print("All done!")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert all PDFs in a folder to images."
    )
    parser.add_argument(
        "directory",
        nargs="?",
        default=".",
        help="Directory containing PDF files (default: current directory)",
    )

    args = parser.parse_args()
    convert_pdfs(args.directory)


if __name__ == "__main__":
    main()
