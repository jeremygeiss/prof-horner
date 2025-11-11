import datetime
import argparse
import requests

# Define the 10 lists from Professor Grant Horner's Bible Reading Plan
reading_lists = [
    # List 1: Gospels (89 chapters)
    [("Matthew", 28), ("Mark", 16), ("Luke", 24), ("John", 21)],
    # List 2: Pentateuch (187 chapters)
    [("Genesis", 50), ("Exodus", 40), ("Leviticus", 27), ("Numbers", 36), ("Deuteronomy", 34)],
    # List 3: Pauline Epistles part 1 (78 chapters)
    [("Romans", 16), ("1 Corinthians", 16), ("2 Corinthians", 13), ("Galatians", 6), ("Ephesians", 6), ("Philippians", 4), ("Colossians", 4), ("Hebrews", 13)],
    # List 4: General Epistles and Revelation (65 chapters)
    [("1 Thessalonians", 5), ("2 Thessalonians", 3), ("1 Timothy", 6), ("2 Timothy", 4), ("Titus", 3), ("Philemon", 1), ("James", 5), ("1 Peter", 5), ("2 Peter", 3), ("1 John", 5), ("2 John", 1), ("3 John", 1), ("Jude", 1), ("Revelation", 22)],
    # List 5: Wisdom (62 chapters)
    [("Job", 42), ("Ecclesiastes", 12), ("Song of Solomon", 8)],
    # List 6: Psalms (150 chapters)
    [("Psalms", 150)],
    # List 7: Proverbs (31 chapters)
    [("Proverbs", 31)],
    # List 8: History (249 chapters)
    [("Joshua", 24), ("Judges", 21), ("Ruth", 4), ("1 Samuel", 31), ("2 Samuel", 24), ("1 Kings", 22), ("2 Kings", 25), ("1 Chronicles", 29), ("2 Chronicles", 36), ("Ezra", 10), ("Nehemiah", 13), ("Esther", 10)],
    # List 9: Prophets (250 chapters)
    [("Isaiah", 66), ("Jeremiah", 52), ("Lamentations", 5), ("Ezekiel", 48), ("Daniel", 12), ("Hosea", 14), ("Joel", 3), ("Amos", 9), ("Obadiah", 1), ("Jonah", 4), ("Micah", 7), ("Nahum", 3), ("Habakkuk", 3), ("Zephaniah", 3), ("Haggai", 2), ("Zechariah", 14), ("Malachi", 4)],
    # List 10: Acts (28 chapters)
    [("Acts", 28)]
]

def get_chapter_reference(book_list, day_index):
    total_chapters = sum(chapters for _, chapters in book_list)
    chapter_index = day_index % total_chapters
    for book, chapters in book_list:
        if chapter_index < chapters:
            return f"{book} {chapter_index + 1}"
        chapter_index -= chapters
    raise ValueError("Invalid chapter index")

def fetch_esv_text(passage, api_key):
    url = "https://api.esv.org/v3/passage/text/"
    params = {
        "q": passage,
        "include-headings": False,
        "include-footnotes": False,
        "include-verse-numbers": True,
        "include-short-copyright": False,
        "include-passage-references": False,
        "indent-poetry": False,
        "line-length": 0  # No wrapping
    }
    headers = {"Authorization": f"Token {api_key}"}
    response = requests.get(url, params=params, headers=headers)
    if response.status_code == 200:
        return response.json()["passages"][0].strip()
    else:
        return f"Error fetching text for {passage}: {response.status_code} - {response.text}"

def main():
    parser = argparse.ArgumentParser(description="Generate daily reading list for Professor Horner's Bible Reading Plan")
    parser.add_argument("--api_key", help="ESV API key to fetch text")
    args = parser.parse_args()
    api_key = args.api_key

    # Get current day of the year (1-366), make 0-based
    today = datetime.date.today()
    day_num = today.timetuple().tm_yday - 1

    print(f"Daily Reading for {today.strftime('%B %d, %Y')} (Day {day_num + 1} of the year):\n")

    for i, book_list in enumerate(reading_lists, start=1):
        reference = get_chapter_reference(book_list, day_num)
        print(f"List {i}: {reference}")
        if api_key:
            text = fetch_esv_text(reference, api_key)
            print(text)
            print("\n" + "=" * 80 + "\n")
        else:
            print()  # Empty line for separation

if __name__ == "__main__":
    main()
