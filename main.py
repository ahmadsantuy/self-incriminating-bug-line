import os

LINE = (
    "Backup failed because I stored it on the drive I formatted "
    "to make room for the backup."
)


def main() -> None:
    assert len((LINE + "\n").encode("utf-8")) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
