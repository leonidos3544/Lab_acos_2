
import json
import argparse
from pathlib import Path

DATA_FILE = Path(__file__).with_name("notes.json")


def load_notes():
    if not DATA_FILE.exists():
        return []

    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Файл {DATA_FILE.name} содержит повреждённый JSON "
            f"(строка {error.lineno})."
        ) from error


def save_notes(notes):
    DATA_FILE.write_text(
        json.dumps(notes, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


def add_note(title, content):
    if not title.strip():
        raise ValueError("Заголовок заметки не может быть пустым.")
    notes = load_notes()

    note_id = max(
        (note["id"] for note in notes),
        default=0
    ) + 1

    notes.append({
        "id": note_id,
        "title": title,
        "content": content
    })

    save_notes(notes)
    print(f"Заметка #{note_id} добавлена.")


def list_notes():
    notes = load_notes()

    if not notes:
        print("Заметок пока нет.")
        return

    for note in notes:
        print(f"\n#{note['id']} — {note['title']}")
        print(note["content"])


def search_notes(query):
    notes = load_notes()

    for note in notes:
        if query.lower() in note["title"].lower():
            print(f"#{note['id']} — {note['title']}")


def delete_note(note_id):
    notes = load_notes()
    updated_notes = [
        note for note in notes
        if note["id"] != note_id
    ]

    if len(updated_notes) == len(notes):
        print("Заметка не найдена.")
        return

    save_notes(updated_notes)
    print("Заметка удалена.")


def main():
    parser = argparse.ArgumentParser(
        description="Notes Manager"
    )

    commands = parser.add_subparsers(
        dest="command",
        required=True
    )

    add = commands.add_parser("add")
    add.add_argument("title")
    add.add_argument("content")

    commands.add_parser("list")

    search = commands.add_parser("search")
    search.add_argument("query")

    delete = commands.add_parser("delete")
    delete.add_argument("id", type=int)

    # Сначала получаем аргументы
    args = parser.parse_args()

    # Затем выполняем команду
    try:
        if args.command == "add":
            add_note(args.title, args.content)
        elif args.command == "list":
            list_notes()
        elif args.command == "search":
            search_notes(args.query)
        elif args.command == "delete":
            delete_note(args.id)

    except ValueError as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
