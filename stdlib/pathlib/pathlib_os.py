from pathlib import Path
import os
import shutil
import tempfile

# --- Path construction ---
p = Path("/tmp") / "study" / "test.txt"
print(p)
print(p.parent)
print(p.name)
print(p.stem)
print(p.suffix)
print(p.parts)

# Resolve ~
home = Path("~").expanduser()
print(home)

# Current directory
cwd = Path.cwd()
print(cwd)


# --- Create, write, read ---
with tempfile.TemporaryDirectory() as tmpdir:
    base = Path(tmpdir)

    # Write text / bytes
    txt = base / "hello.txt"
    txt.write_text("line1\nline2\nline3\n")
    print(txt.read_text())

    bin_file = base / "data.bin"
    bin_file.write_bytes(b"\x00\x01\x02\x03")
    print(bin_file.read_bytes())

    # Open like a file
    with txt.open("r") as f:
        for line in f:
            print(line.rstrip())

    # Create dirs
    nested = base / "a" / "b" / "c"
    nested.mkdir(parents=True, exist_ok=True)
    print(nested.exists())

    # Glob
    (base / "foo.py").write_text("# foo")
    (base / "bar.py").write_text("# bar")
    (base / "a" / "baz.py").write_text("# baz")

    print("*.py:", list(base.glob("*.py")))
    print("**/*.py:", list(base.rglob("*.py")))

    # Iterdir
    for entry in base.iterdir():
        print(f"  {'DIR' if entry.is_dir() else 'FILE'} {entry.name}")

    # Stat
    stat = txt.stat()
    print(f"size: {stat.st_size}")

    # Rename and copy
    moved = txt.rename(base / "renamed.txt")
    copy  = shutil.copy2(moved, base / "copy.txt")
    print(Path(copy).read_text())

    # Walk (Python 3.12+)
    for dirpath, dirnames, filenames in base.walk():
        level = len(Path(dirpath).relative_to(base).parts)
        print("  " * level + Path(dirpath).name + "/")
        for fn in filenames:
            print("  " * (level+1) + fn)


# --- os.environ ---
path_env = os.environ.get("PATH", "")
print(f"PATH entries: {len(path_env.split(':'))}")
