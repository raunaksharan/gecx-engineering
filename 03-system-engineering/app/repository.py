import json
from pathlib import Path

from .models import Product


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "products.json"


def load_products() -> list[Product]:
    # This is intentionally file-backed rather than database-backed. For a
    # portfolio project, a JSON fixture keeps the entire retrieval path visible
    # to a reviewer and avoids hiding the interesting part behind infrastructure.
    with DATA_FILE.open(encoding="utf-8") as file:
        raw_products = json.load(file)

    return [Product.model_validate(item) for item in raw_products]
