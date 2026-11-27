
from pathlib import Path
import shutil

# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path("lessons/golang")

TOTAL_FILES = 1000
FILES_PER_FOLDER = 100
TOTAL_FOLDERS = TOTAL_FILES // FILES_PER_FOLDER

# Set True to move files into folders.
# Set False to copy files instead.
MOVE_FILES = True

# ============================================================
# ORGANIZE FILES
# ============================================================

def organize_files():
    if not BASE_DIR.exists():
        print(f"[ERROR] Directory not found: {BASE_DIR}")
        return

    print("=" * 60)
    print("DSA LESSON ORGANIZER")
    print("=" * 60)

    success = 0
    missing = []

    for day in range(1, TOTAL_FILES + 1):

        # Calculate folder number
        folder_number = ((day - 1) // FILES_PER_FOLDER) + 1

        # Create folder: 01, 02, ..., 10
        target_folder = BASE_DIR / f"{folder_number:02d}"
        target_folder.mkdir(parents=True, exist_ok=True)

        # Source file
        filename = f"day-{day:04d}.md"
        source_file = BASE_DIR / filename

        # Destination file
        destination_file = target_folder / filename

        if not source_file.exists():
            # Already organized? Skip if destination exists.
            if destination_file.exists():
                success += 1
                continue

            missing.append(filename)
            continue

        try:
            if MOVE_FILES:
                shutil.move(
                    str(source_file),
                    str(destination_file)
                )
            else:
                shutil.copy2(
                    str(source_file),
                    str(destination_file)
                )

            success += 1

        except Exception as error:
            print(f"[ERROR] {filename}: {error}")

    # ========================================================
    # SUMMARY
    # ========================================================

    print("\n" + "=" * 60)
    print("ORGANIZATION COMPLETED")
    print("=" * 60)

    print(f"Base directory : {BASE_DIR}")
    print(f"Total folders  : {TOTAL_FOLDERS}")
    print(f"Files processed: {success}")
    print(f"Missing files  : {len(missing)}")
    print(f"Operation      : {'MOVE' if MOVE_FILES else 'COPY'}")

    for i in range(1, TOTAL_FOLDERS + 1):
        start = (i - 1) * FILES_PER_FOLDER + 1
        end = i * FILES_PER_FOLDER

        print(
            f"Folder {i:02d}: "
            f"day-{start:04d}.md -> day-{end:04d}.md"
        )

    if missing:
        print("\nMissing files:")
        for filename in missing:
            print(f"  - {filename}")

    print("=" * 60)


if __name__ == "__main__":
    organize_files()
