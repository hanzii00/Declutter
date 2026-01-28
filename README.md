# Empty Files & Folders Cleaner

A Python script to safely find and delete empty files and folders from your file system.

## Features

- 🔍 **Dry-run mode by default** - Preview what would be deleted before actually deleting
- 🛡️ **Safety confirmations** - Asks for confirmation before deleting
- 📁 **Flexible options** - Delete only files, only folders, or both
- 📊 **Detailed reporting** - Shows exactly what was found and deleted
- ⚡ **Recursive search** - Searches through all subdirectories

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Installation

Simply download the `delete_empty_files.py` script. No installation needed!

```bash
# Make it executable (Linux/Mac)
chmod +x delete_empty_files.py
```

## Usage

### Basic Usage

```bash
# Preview empty files and folders in current directory (safe, nothing deleted)
python delete_empty_files.py

# Preview empty files and folders in specific directory
python delete_empty_files.py /path/to/folder

# Actually delete empty items (with confirmation)
python delete_empty_files.py /path/to/folder --delete

# Delete without confirmation prompt
python delete_empty_files.py /path/to/folder --delete --yes
```

### Advanced Options

```bash
# Only find and delete empty files
python delete_empty_files.py /path/to/folder --files-only --delete

# Only find and delete empty folders
python delete_empty_files.py /path/to/folder --folders-only --delete

# Use current directory
python delete_empty_files.py . --delete
```

### Command Line Options

| Option | Description |
|--------|-------------|
| `path` | Directory to search (default: current directory) |
| `--delete` | Actually delete items (default is dry-run/preview mode) |
| `--yes`, `-y` | Skip confirmation prompt |
| `--files-only` | Only process empty files |
| `--folders-only` | Only process empty folders |
| `--help`, `-h` | Show help message |

## Examples

### Example 1: Safe preview
```bash
$ python delete_empty_files.py ~/Downloads
Searching for empty items in: /home/user/Downloads
------------------------------------------------------------

Found 3 empty file(s):
  - /home/user/Downloads/test.txt
  - /home/user/Downloads/empty.log
  - /home/user/Downloads/data.csv

Found 2 empty folder(s):
  - /home/user/Downloads/temp
  - /home/user/Downloads/old_files

============================================================
DRY RUN MODE - Nothing was deleted
Run with --delete flag to actually delete these items
```

### Example 2: Delete with confirmation
```bash
$ python delete_empty_files.py ~/Downloads --delete
Searching for empty items in: /home/user/Downloads
------------------------------------------------------------

Found 3 empty file(s):
  - /home/user/Downloads/test.txt
  - /home/user/Downloads/empty.log
  - /home/user/Downloads/data.csv

Found 2 empty folder(s):
  - /home/user/Downloads/temp
  - /home/user/Downloads/old_files

============================================================
Delete 5 item(s)? (yes/no): yes

Deleting items...
------------------------------------------------------------
✓ Deleted file: /home/user/Downloads/test.txt
✓ Deleted file: /home/user/Downloads/empty.log
✓ Deleted file: /home/user/Downloads/data.csv
✓ Deleted folder: /home/user/Downloads/temp
✓ Deleted folder: /home/user/Downloads/old_files

============================================================
Summary:
  Files deleted: 3/3
  Folders deleted: 2/2
  Total deleted: 5/5
```

### Example 3: Delete only empty files
```bash
$ python delete_empty_files.py ~/Documents --files-only --delete --yes
Searching for empty items in: /home/user/Documents
------------------------------------------------------------

Found 5 empty file(s):
  - /home/user/Documents/notes.txt
  - /home/user/Documents/todo.md
  (... more files ...)

Deleting items...
------------------------------------------------------------
✓ Deleted file: /home/user/Documents/notes.txt
✓ Deleted file: /home/user/Documents/todo.md
(... more deletions ...)

============================================================
Summary:
  Files deleted: 5/5
  Folders deleted: 0/0
  Total deleted: 5/5
```

## Safety Features

1. **Dry-run by default**: Without `--delete`, the script only shows what would be deleted
2. **Confirmation prompt**: Asks for confirmation before deleting (unless `--yes` is used)
3. **Error handling**: Handles permission errors and other issues gracefully
4. **Bottom-up folder deletion**: Ensures nested empty folders are properly detected

## Common Use Cases

- **Clean Downloads folder**: `python delete_empty_files.py ~/Downloads --delete`
- **Clean project directories**: `python delete_empty_files.py ~/projects --delete`
- **Remove empty temp files**: `python delete_empty_files.py /tmp --files-only --delete`
- **Find empty folders only**: `python delete_empty_files.py . --folders-only`

## Caution

⚠️ **Important Notes:**
- Always run without `--delete` first to preview what will be deleted
- Be careful when running with `--yes` as it won't ask for confirmation
- Some applications create empty files intentionally (like lock files)
- Consider excluding system directories and critical folders

## License

Free to use and modify as needed.
