import json
from datetime import date
from pathlib import Path

STATS_FILE = Path("club_stats.json")
MINUTES_FILE = Path("minutes.txt")


def calculate_average_pages(pages_list: list[int]) -> float:
    """Return the average of a list of page counts, or 0.0 if empty."""
    if not pages_list:
        return 0.0
    return sum(pages_list) / len(pages_list)


def get_member_pages() -> list[int]:
    """Prompt the user to enter comma-separated page counts."""
    raw_input = input("Enter pages read by each member (comma-separated, e.g. 120, 85, 200): ")
    pages = []
    for item in raw_input.split(","):
        cleaned = item.strip()
        if cleaned.isdigit():
            pages.append(int(cleaned))
        elif cleaned:
            print(f"Skipping invalid entry: '{cleaned}'")
    return pages


def load_history() -> list[dict]:
    """Load past weekly sessions if the JSON file already exists."""
    if STATS_FILE.exists():
        with STATS_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    return []


def main() -> None:
    pages = get_member_pages()
    if not pages:
        print("No valid page numbers entered. Exiting.")
        return

    average_pages = round(calculate_average_pages(pages), 2)
    today_text = date.today().strftime("%d %B %Y")

    print(f"\nAverage pages read this week: {average_pages}")
    print(f"Date: {today_text}")

    # Append to minutes.txt so past weeks are preserved
    with MINUTES_FILE.open("a", encoding="utf-8") as f:
        f.write(f"[{today_text}] Members: {len(pages)} | Average Pages: {average_pages}\n")

    # Load old history, add the new week, and save everything back
    history = load_history()
    history.append({
        "date": today_text,
        "member_count": len(pages),
        "pages": pages,
        "average_pages": average_pages,
    })

    with STATS_FILE.open("w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)

    print(f"Saved session! Total weeks recorded: {len(history)}")


if __name__ == "__main__":
    main()
