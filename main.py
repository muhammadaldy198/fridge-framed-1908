from pathlib import Path

# Smart fridge contingency, different cluster from the socks
# stare: he apologized to the cheesecake and framed the fridge,
# and the fridge light flickered twice in protest.
LINE = (
    "3:12 AM: he apologized to the cheesecake, took the cookie "
    "instead, and blamed me in the group chat."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "cheesecake" not in LINE or "group chat" not in LINE:
        raise ValueError("the framing is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
