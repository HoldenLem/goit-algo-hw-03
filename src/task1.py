import shutil
import sys
from pathlib import Path


def ensure_directory(path: Path) -> None:
    """Create a directory if it does not already exist."""
    try:
        path.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"Error creating directory {path}: {e}")


def get_extension_dir(extension: str, base_dist: Path) -> Path:
    """
       Return a directory path where files with the given extension
       should be copied. Creates the directory if necessary.
    """
    ext_dir = base_dist / extension
    ensure_directory(ext_dir)
    return ext_dir


def copy_files_recursively(src: Path, dist: Path) -> None:
    """
    Recursively traverse the source directory and copy each file
    into a subfolder within 'dist' named according to the file extension.
    """
    if not src.exists():
        print(f"Source path does not exist: {src}")
        return

    if src.is_dir():
        for child in src.iterdir():
            copy_files_recursively(child, dist)
        return

    if src.is_file():
        ext = src.suffix.lower() or "_no_ext"
        dest_dir = get_extension_dir(ext, dist)

        dest_file = dest_dir / src.name
        if src.resolve() == dest_file.resolve():
            return

        try:
            shutil.copy2(src, dest_file)
        except OSError as e:
            print(f"Failed to copy {src}: {e}")


def parse_arguments() -> tuple[Path, Path | None]:
    """
    Parse command-line arguments and return a tuple:
    (source_path, destination_path).
    """
    if len(sys.argv) < 2:
        print("Usage: python script.py <source_dir> [destination_dir]")
        return None, None

    src = Path(sys.argv[1]).expanduser().resolve()

    if not src.exists() or not src.is_dir():
        print("Source path must be an existing directory.")
        return None, None

    dest = (
        Path(sys.argv[2]).expanduser().resolve()
        if len(sys.argv) > 2
        else Path(__file__).resolve().parent.parent / "dist"
    )

    return src, dest

def run_test_scenario():
    """
    Create a temporary folder structure and run the copying logic against it.
    Useful for quick local debugging without providing paths manually.
    """
    print("Running test scenario...")

    test_root = Path("test_source")
    test_dist = Path("test_dist")

    ensure_directory(test_root)
    ensure_directory(test_dist)

    (test_root / "sub").mkdir(exist_ok=True)
    (test_root / "file1.txt").write_text("hello")
    (test_root / "file2.jpg").write_text("binary?")
    (test_root / "sub" / "nested.py").write_text("print('test')")

    print("Test files created.")
    copy_files_recursively(test_root, test_dist)

    print("Test completed. Check 'test_dist' directory.")


def main():
    if "--test" in sys.argv:
        run_test_scenario()
        return

    src, dest = parse_arguments()
    if src is None:
        return

    ensure_directory(dest)
    copy_files_recursively(src, dest)


if __name__ == "__main__":
    main()
