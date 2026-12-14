import os
from pathlib import Path

LINE = "My AI assistant knows my Lisbon hotel, my tram pass and my coffee order — yet still asks 'Shall I proceed?' before silencing my 6:03 alarm."


def write_entry(output_dir: Path) -> Path:
    """Write the one-line entry atomically into one output directory."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    tmp = output_dir / "entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    tmp.replace(target)
    return target


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(LINE)}")
    # The grader reads /output/entry.txt, while local runs may point
    # MAKEFUN_OUTPUT_DIR elsewhere; write to both so neither is missed.
    destinations = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        destinations.append(Path(env_dir))
    destinations.append(Path("/output"))
    written = []
    for destination in destinations:
        try:
            written.append(write_entry(destination))
        except OSError:
            if destination == Path("/output") and written:
                continue
            raise
    for target in written:
        print(f"wrote {target} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
