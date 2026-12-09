import json
from pathlib import Path

from jsonschema import Draft202012Validator


SCHEMA_PATH = Path(__file__).resolve().parents[1] / "schemas" / "item_public.json"
LIST_SCHEMA_PATH = SCHEMA_PATH.with_name("items_public.json")


def load_items_list_schema() -> dict:
    list_schema = json.loads(LIST_SCHEMA_PATH.read_text(encoding="utf-8"))
    item_schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    list_schema["$defs"] = {"ItemPublic": item_schema}
    return list_schema

def test_create_item_matches_response_schema(items_client):
    response = items_client.create_item({"title": "Contract check"})
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(
        schema,
        format_checker=Draft202012Validator.FORMAT_CHECKER,
    )
    validator.validate(response.json())


def test_list_items_matches_response_schema(items_client):
    created = items_client.create_item({"title": "Блокнот"})
    assert created.status_code == 200, created.text

    response = items_client.list_items()
    assert response.status_code == 200, response.text
    payload = response.json()

    validator = Draft202012Validator(
        load_items_list_schema(),
        format_checker=Draft202012Validator.FORMAT_CHECKER,
    )
    validator.validate(payload)

    returned_ids = [item["id"] for item in payload["data"]]
    assert created.json()["id"] in returned_ids
