import json
from typing import TypedDict

DATA_FILENAME = "data/blog_data.json"


class BlogEntry(TypedDict):
    id: int
    author: str
    title: str
    content: str


def load_blog_entries() -> list[BlogEntry]:
    with open(DATA_FILENAME, "r", encoding="UTF-8") as data:
        return json.load(data)


def add_blog_entry(author: str, title: str, content: str):
    blog_entries = load_blog_entries()
    entry_id = get_new_id(blog_entries)
    blog_entries.append(
        {"id": entry_id, "author": author, "title": title, "content": content}
    )
    save_blog_entries(blog_entries)


def save_blog_entries(blog_entries: list[BlogEntry]):
    json_str = json.dumps(blog_entries)
    with open(DATA_FILENAME, "w", encoding="UTF-8") as data:
        data.write(json_str)


def delete_blog_entry(entry_id: int):
    blog_entries = load_blog_entries()
    blog_entries = [
        entry for entry in blog_entries if entry.get("id") != entry_id
    ]
    save_blog_entries(blog_entries)


def fetch_entry_by_id(entry_id: int) -> BlogEntry:
    blog_entries = load_blog_entries()
    return next(
        (entry for entry in blog_entries if entry["id"] == entry_id), None
    )


def update_blog_entry(entry_id: int, author: str, title: str, content: str):
    blog_entries = load_blog_entries()
    blog_entry = fetch_entry_by_id(entry_id)
    entry_index = blog_entries.index(blog_entry)
    updated_entry = {
        "id": entry_id, "author": author, "title": title, "content": content
    }
    blog_entries[entry_index] = updated_entry
    save_blog_entries(blog_entries)


def get_new_id(blog_entries: list[BlogEntry]) -> int:
    existing_ids = {entry["id"] for entry in blog_entries}
    new_id = 1
    while new_id in existing_ids:
        new_id += 1
    return new_id

print(update_blog_entry(2, "Test", "Test", "Test"))