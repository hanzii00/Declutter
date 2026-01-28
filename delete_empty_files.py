"""
Script to delete empty files and folders from a directory.
Includes safety features like dry-run mode and user confirmation.
"""

import os
import argparse
import sys
from pathlib import Path


def is_empty_file(file_path):
    """Check if a file is empty (0 bytes)."""
    try:
        return os.path.getsize(file_path) == 0
    except OSError:
        return False


def is_empty_folder(folder_path):
    """Check if a folder is empty (contains no files or subdirectories)."""
    try:
        return len(os.listdir(folder_path)) == 0
    except OSError:
        return False


def find_empty_items(root_path, include_files=True, include_folders=True):
    empty_files = []
    empty_folders = []
    
    for dirpath, dirnames, filenames in os.walk(root_path, topdown=False):
        if include_files:
            for filename in filenames:
                file_path = os.path.join(dirpath, filename)
                if is_empty_file(file_path):
                    empty_files.append(file_path)
        
        # Check folders (topdown=False ensures we check from bottom up)
        if include_folders:
            for dirname in dirnames:
                folder_path = os.path.join(dirpath, dirname)
                if is_empty_folder(folder_path):
                    empty_folders.append(folder_path)
    
    return empty_files, empty_folders


def delete_items(items, item_type="item"):
    """
    Delete a list of files or folders.
    
    Args:
        items: List of paths to delete
        item_type: Description of what's being deleted (for messages)
    
    Returns:
        Number of successfully deleted items
    """
    deleted_count = 0
    
    for item in items:
        try:
            if os.path.isfile(item):
                os.remove(item)
            elif os.path.isdir(item):
                os.rmdir(item)
            print(f"✓ Deleted {item_type}: {item}")
            deleted_count += 1
        except Exception as e:
            print(f"✗ Failed to delete {item}: {e}", file=sys.stderr)
    
    return deleted_count


def main():
    parser = argparse.ArgumentParser(
        description="Delete empty files and folders from a directory",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s /path/to/folder                    # Preview what would be deleted
  %(prog)s /path/to/folder --delete           # Actually delete empty items
  %(prog)s /path/to/folder --files-only       # Only delete empty files
  %(prog)s /path/to/folder --folders-only     # Only delete empty folders
  %(prog)s . --delete --yes                   # Delete without confirmation
        """
    )
    
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Path to search (default: current directory)"
    )
    
    parser.add_argument(
        "--delete",
        action="store_true",
        help="Actually delete items (default is dry-run mode)"
    )
    
    parser.add_argument(
        "--yes", "-y",
        action="store_true",
        help="Skip confirmation prompt"
    )
    
    parser.add_argument(
        "--files-only",
        action="store_true",
        help="Only process empty files"
    )
    
    parser.add_argument(
        "--folders-only",
        action="store_true",
        help="Only process empty folders"
    )
    
    args = parser.parse_args()
    
    search_path = os.path.abspath(args.path)
    if not os.path.exists(search_path):
        print(f"Error: Path '{search_path}' does not exist", file=sys.stderr)
        return 1
    
    if not os.path.isdir(search_path):
        print(f"Error: Path '{search_path}' is not a directory", file=sys.stderr)
        return 1
    
    include_files = not args.folders_only
    include_folders = not args.files_only
    
    print(f"Searching for empty items in: {search_path}")
    print("-" * 60)
    
    # Find empty items
    empty_files, empty_folders = find_empty_items(
        search_path,
        include_files=include_files,
        include_folders=include_folders
    )
    
    # Display results
    if empty_files:
        print(f"\nFound {len(empty_files)} empty file(s):")
        for file in empty_files:
            print(f"  - {file}")
    
    if empty_folders:
        print(f"\nFound {len(empty_folders)} empty folder(s):")
        for folder in empty_folders:
            print(f"  - {folder}")
    
    total_items = len(empty_files) + len(empty_folders)
    
    if total_items == 0:
        print("\n✓ No empty files or folders found!")
        return 0
    
    if not args.delete:
        print("\n" + "=" * 60)
        print("DRY RUN MODE - Nothing was deleted")
        print("Run with --delete flag to actually delete these items")
        return 0
    
    if not args.yes:
        print("\n" + "=" * 60)
        response = input(f"Delete {total_items} item(s)? (yes/no): ").strip().lower()
        if response not in ["yes", "y"]:
            print("Cancelled.")
            return 0
    
    print("\nDeleting items...")
    print("-" * 60)
    
    deleted_files = 0
    deleted_folders = 0
    
    if empty_files:
        deleted_files = delete_items(empty_files, "file")
    
    if empty_folders:
        deleted_folders = delete_items(empty_folders, "folder")
    
    print("\n" + "=" * 60)
    print(f"Summary:")
    print(f"  Files deleted: {deleted_files}/{len(empty_files)}")
    print(f"  Folders deleted: {deleted_folders}/{len(empty_folders)}")
    print(f"  Total deleted: {deleted_files + deleted_folders}/{total_items}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
