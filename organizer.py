import os
import shutil
import argparse
from pathlib import Path

# Mapping of file extensions to categories
CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.svg', '.webp'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.pages', '.odt', '.ppt', '.pptx', '.xls', '.xlsx', '.csv'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Audio': ['.mp3', '.wav', '.aac', '.flac', '.m4a'],
    'Video': ['.mp4', '.mov', '.avi', '.mkv', '.wmv'],
    'Applications': ['.dmg', '.pkg', '.app'],
    'Code': ['.py', '.js', '.html', '.css', '.json', '.md', '.ts', '.sh'],
}

def get_category(extension):
    """Finds the category for a given file extension."""
    extension = extension.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return 'Others'

def organize_folder(source_dir, dry_run=False):
    """Organizes the files in the source_dir into categorized subfolders."""
    source_path = Path(source_dir).expanduser()
    
    if not source_path.exists():
        print(f"Error: {source_path} does not exist.")
        return

    print(f"Organizing: {source_path}")
    if dry_run:
        print("--- DRY RUN MODE ---")

    files = [f for f in source_path.iterdir() if f.is_file() and not f.name.startswith('.')]
    
    if not files:
        print("No files to organize.")
        return

    summary = {}

    for file_path in files:
        category = get_category(file_path.suffix)
        target_dir = source_path / category
        
        if not dry_run:
            target_dir.mkdir(exist_ok=True)
        
        target_path = target_dir / file_path.name
        
        # Handle duplicates
        if target_path.exists():
            counter = 1
            while target_path.exists():
                new_name = f"{file_path.stem}_{counter}{file_path.suffix}"
                target_path = target_dir / new_name
                counter += 1
        
        if dry_run:
            print(f"[WOULD MOVE] {file_path.name} -> {category}/")
        else:
            shutil.move(str(file_path), str(target_path))
            print(f"[MOVED] {file_path.name} -> {category}/")
        
        summary[category] = summary.get(category, 0) + 1

    print("\nOrganization Complete!")
    print("Summary:")
    for cat, count in summary.items():
        print(f" - {cat}: {count} files")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organize a folder by file type.")
    parser.add_argument("directory", nargs="?", default="~/Downloads", help="Directory to organize (default: ~/Downloads)")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be done without moving files")
    
    args = parser.parse_args()
    organize_folder(args.directory, dry_run=args.dry_run)
