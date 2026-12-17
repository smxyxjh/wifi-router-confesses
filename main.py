"""Write the Wi-Fi router's confession to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I die at every movie climax because you named me "
    "'PrettyFlyForAWifi' and I have carried that shame for six years."
)


def main() -> None:
    if "\n" in LINE:
        raise ValueError("router confession must be a single line")
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"router confession length out of range: {len(LINE)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
