"""
Module for managing blog entries.

Provides functions to load, save, add, delete, update,
and fetch blog entries from a JSON file.

Types:
- BlogEntry: TypedDict defining the structure of a blog entry.

Constant:
- DATA_FILENAME: Path to the JSON file containing blog data.
"""
import json
from typing import TypedDict

DATA_FILENAME = "data/blog_data.json"


class BlogEntry(TypedDict):
    """
    TypedDict representing a blog entry.

    Attributes:
        id (int): Unique ID of the blog entry.
        author (str): Name of the author.
        title (str): Title of the blog entry.
        content (str): Content of the blog entry.
    """
    id: int
    author: str
    title: str
    content: str


def load_blog_entries() -> list[BlogEntry]:
    """
    Loads all blog entries from the JSON file.

    Returns:
        list[BlogEntry]: List of stored blog entries.
    """
    with open(DATA_FILENAME, "r", encoding="UTF-8") as data:
        return json.load(data)


def add_blog_entry(author: str, title: str, content: str):
    """
    Adds a new blog entry and saves it to the JSON file.

    Args:
        author (str): Name of the author.
        title (str): Title of the blog entry.
        content (str): Content of the blog entry.
    """
    blog_entries = load_blog_entries()
    entry_id = get_new_id(blog_entries)
    blog_entries.append(
        {"id": entry_id, "author": author, "title": title, "content": content}
    )
    save_blog_entries(blog_entries)


def save_blog_entries(blog_entries: list[BlogEntry]):
    """
    Saves the provided list of blog entries to the JSON file.

    Args:
        blog_entries (list[BlogEntry]): List of entries to save.
    """
    json_str = json.dumps(blog_entries)
    with open(DATA_FILENAME, "w", encoding="UTF-8") as data:
        data.write(json_str)


def delete_blog_entry(entry_id: int):
    """
    Deletes a blog entry by its ID.

    Args:
        entry_id (int): ID of the blog entry to delete.
    """
    blog_entries = load_blog_entries()
    blog_entries = [
        entry for entry in blog_entries if entry.get("id") != entry_id
    ]
    save_blog_entries(blog_entries)


def fetch_entry_by_id(entry_id: int) -> BlogEntry:
    """
    Fetches a blog entry by its ID.

    Args:
        entry_id (int): ID of the blog entry to fetch.

    Returns:
        BlogEntry | None: The blog entry if found, otherwise None.
    """
    blog_entries = load_blog_entries()
    return next(
        (entry for entry in blog_entries if entry["id"] == entry_id), None
    )


def update_blog_entry(entry_id: int, author: str, title: str, content: str):
    """
    Updates an existing blog entry by its ID.

    Args:
        entry_id (int): ID of the blog entry to update.
        author (str): New author name.
        title (str): New title.
        content (str): New content.
    """
    blog_entries = load_blog_entries()
    blog_entry = fetch_entry_by_id(entry_id)
    entry_index = blog_entries.index(blog_entry)
    updated_entry = {
        "id": entry_id, "author": author, "title": title, "content": content
    }
    blog_entries[entry_index] = updated_entry
    save_blog_entries(blog_entries)


def get_new_id(blog_entries: list[BlogEntry]) -> int:
    """
    Finds the smallest unused ID for a new blog entry.

    Args:
        blog_entries (list[BlogEntry]): List of existing blog entries.

    Returns:
        int: New unique ID for a blog entry.
    """
    existing_ids = {entry["id"] for entry in blog_entries}
    new_id = 1
    while new_id in existing_ids:
        new_id += 1
    return new_id
