#!/usr/bin/env python3
import os
import sys
from datetime import datetime

NOTES_DIR = "notes"

def ensure_notes_dir():
    if not os.path.exists(NOTES_DIR):
        os.makedirs(NOTES_DIR)

def create_note(title):
    ensure_notes_dir()
    date = datetime.now().strftime("%Y-%m-%d")
    filename = f"{date}-{title.replace(' ', '_')}.md"
    filepath = os.path.join(NOTES_DIR, filename)

    template = f"# {title}\n\nCreated on {date}\n\n---\n\n"

    with open(filepath, "w") as f:
        f.write(template)

    print(f"📄 Note created: {filepath}")

def main():
    if len(sys.argv) < 2:
        print("Usage: note <command> [arguments]")
        return

    command = sys.argv[1]

    if command == "new":
        if len(sys.argv) < 3:
            print("Usage: note new \"Title\"")
            return
        title = " ".join(sys.argv[2:])
        create_note(title)

    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()
