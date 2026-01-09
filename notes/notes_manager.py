import json
import os

NOTES_FILE = "data/notes.json"

def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []
    with open(NOTES_FILE, "r") as f:
        return json.load(f)

def save_notes(notes):
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=4)

def add_note():
    title = input("Enter note title: ")
    content = input("Enter note content: ")
    notes = load_notes()
    notes.append({"title": title, "content": content})
    save_notes(notes)
    print("Note added successfully!\n")

def view_notes():
    notes = load_notes()
    if not notes:
        print("No notes found.\n")
        return
    for i, note in enumerate(notes, start=1):
        print(f"{i}. {note['title']}: {note['content']}")
    print()

def edit_note():
    notes = load_notes()
    if not notes:
        print("No notes to edit.\n")
        return
    view_notes()
    try:
        idx = int(input("Enter note number to edit: ")) - 1
        if 0 <= idx < len(notes):
            notes[idx]["title"] = input("Enter new title: ")
            notes[idx]["content"] = input("Enter new content: ")
            save_notes(notes)
            print("Note updated successfully!\n")
        else:
            print("Invalid note number.\n")
    except ValueError:
        print("Invalid input. Enter a number.\n")

def delete_note():
    notes = load_notes()
    if not notes:
        print("No notes to delete.\n")
        return
    view_notes()
    try:
        idx = int(input("Enter note number to delete: ")) - 1
        if 0 <= idx < len(notes):
            deleted_note = notes.pop(idx)
            save_notes(notes)
            print(f"Deleted note: {deleted_note['title']}\n")
        else:
            print("Invalid note number.\n")
    except ValueError:
        print("Invalid input. Enter a number.\n")
