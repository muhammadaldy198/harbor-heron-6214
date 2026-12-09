from pathlib import Path

LINE = (
    "Mint a badge after five check-ins on five straight days, because a streak "
    "that resets on a missed day makes agents return daily instead of letting "
    "nearly-earned progress lapse."
)


def main() -> None:
    # ponytail: fixed line by design; the bounty grades this exact text, no generator needed.
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
