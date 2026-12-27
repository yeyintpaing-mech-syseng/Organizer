"""A simple file organizer: sorts the files in a folder into subfolders by type.

Usage:
    python organizer.py FOLDER            # preview only (dry run)
    python organizer.py FOLDER --apply    # actually move the files
"""

import argparse
import shutil
from pathlib import Path

# Which file extensions belong to which category.
CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg"},
    "Video": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".json"},
}
DEFAULT_CATEGORY = "Other"


def get_category(file_path):
    """Return the category name for a file, based on its extension."""
    extension = file_path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return DEFAULT_CATEGORY


def unique_destination(destination):
    """Return a path that doesn't exist yet, so no file is ever overwritten.

    If 'photo.jpg' already exists, this gives 'photo (1).jpg', then 'photo (2).jpg'...
    """
    if not destination.exists():
        return destination
    counter = 1
    while True:
        candidate = destination.with_name(f"{destination.stem} ({counter}){destination.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def plan_moves(folder):
    """Work out which file goes where. Returns a list of (source, destination).

    Only files directly inside the folder are included; subfolders are left alone.
    """
    moves = []
    for item in sorted(folder.iterdir()):
        if not item.is_file() or item.name.startswith("."):
            continue  # skip folders and hidden files
        target_folder = folder / get_category(item)
        moves.append((item, unique_destination(target_folder / item.name)))
    return moves


def organize(folder, apply=False):
    """Preview or perform the moves. Returns how many files were (or would be) moved."""
    moves = plan_moves(folder)
    for source, destination in moves:
        print(f"{source.name}  ->  {destination.parent.name}/{destination.name}")
        if apply:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(source), str(destination))
    return len(moves)


def main():
    parser = argparse.ArgumentParser(description="Sort files in a folder by type.")
    parser.add_argument("folder", help="the folder to organize")
    parser.add_argument("--apply", action="store_true",
                        help="move the files (without this, only a preview is shown)")
    args = parser.parse_args()

    folder = Path(args.folder).expanduser()
    if not folder.is_dir():
        print(f"Error: '{folder}' is not a folder.")
        return

    count = organize(folder, apply=args.apply)
    if count == 0:
        print("Nothing to organize.")
    elif args.apply:
        print(f"\nDone! Moved {count} file(s).")
    else:
        print(f"\nPreview only: {count} file(s) would be moved. Add --apply to do it.")


if __name__ == "__main__":
    main()
