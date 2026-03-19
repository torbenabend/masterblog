import json
from typing import TypedDict

DATA_FILENAME = "data/blog_data.json"


class BlogEntries(TypedDict):
    id: int
    author: str
    title: str
    content: str


def load_blog_entries() -> list[BlogEntries]:
    with open(DATA_FILENAME, "r", encoding="UTF-8") as data:
        return json.load(data)


def add_blog_entry(author: str, title: str, content: str):
    blog_entries = load_blog_entries()
    entry_id = get_new_id(blog_entries)
    blog_entries.append(
        {"id": entry_id, "author": author, "title": title, "content": content}
    )
    save_blog_entries(blog_entries)


def save_blog_entries(blog_entries: list[BlogEntries]):
    json_str = json.dumps(blog_entries)
    with open(DATA_FILENAME, "w", encoding="UTF-8") as data:
        data.write(json_str)


def delete_blog_entry(entry_id: int):
    blog_entries = load_blog_entries()
    blog_entries = [
        entry for entry in blog_entries if entry.get("id") != entry_id
    ]
    save_blog_entries(blog_entries)


def get_new_id(blog_entries: list[BlogEntries]) -> int:
    existing_ids = {entry["id"] for entry in blog_entries}
    new_id = 1
    while new_id in existing_ids:
        new_id += 1
    return new_id
