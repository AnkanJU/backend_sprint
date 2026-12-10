
def clean_tags(raw_tags: list[str]) -> list[str]:
    return [
        tag.strip().lower()
        for tag in raw_tags
        if tag.strip()
    ]


def safe_get_item(items: list[dict], item_id: int) -> dict:
    for item in items:
        if item.get("id") == item_id:
            return item

    raise ValueError(f"Item with id {item_id} not found")
