import json
from typing import TypedDict


DATA_FILENAME = "data/blog_data.json"


class BlogEntries(TypedDict):
    id: int
    author: str
    title: str
    content: str


def load_blog_entries() -> BlogEntries:
    with open(DATA_FILENAME, "r", encoding="UTF-8") as data:
        return json.load(data)
