import os

import pytest
from dotenv import load_dotenv

import requests
import logging

logger = logging.getLogger(__name__)
load_dotenv()


def test_created_item_can_be_read(authenticated_user, items_client):
    
    run_id = authenticated_user.run_id
    headers = authenticated_user.headers
    
    base_url = os.environ['BASE_URL']
    
    item_data = {
        "title": f"QA item {run_id}",
        "description": "Created by the API test",
    }

    response = items_client.create_item(item_data)
    assert response.status_code == 200, response.text
    
    item_id = response.json()["id"]
    logger.info(f"Get item: {item_id}")
    
    read_response = requests.get(
        f"{base_url}/items/{item_id}",
        headers=headers,
        timeout=5,
    )
    assert read_response.status_code == 200, read_response.text

    item = read_response.json()
    assert item["id"] == item_id
    assert item["title"] == item_data["title"]
    assert item["description"] == item_data["description"]


@pytest.mark.parametrize(
    "title_fields",
    [
        pytest.param({}, id="missing"),
        pytest.param({"title": None}, id="null"),
        pytest.param({"title": ""}, id="empty"),
        pytest.param({"title": "a" * 256}, id="too-long"),
    ],
)
def test_create_item_rejects_invalid_title(title_fields, items_client):
    
    item_data = {"description": "Validation test", **title_fields}

    response = items_client.create_item(item_data)
    assert response.status_code == 422, (
        f"Expected 422, got {response.status_code}"
    )
    
    errors = response.json()["detail"]
    locations = [error["loc"] for error in errors]
    assert ["body", "title"] in locations, f"Unexpected error fields: {locations}"


@pytest.mark.parametrize(
    "title_fields",
    [
        pytest.param({"title": "a"}, id="length 1"),
        pytest.param({"title": "a"*255}, id="length 255"),
    ],
)
def test_create_item_accepts_title_at_length_limits(title_fields, items_client):

    item_data = {"description": "Validation test", **title_fields}

    response = items_client.create_item(item_data)
    assert response.status_code == 200, (
        f"Expected 200, got {response.status_code}"
    )
    
    assert response.json()["title"] == item_data["title"]

def test_list_items_paginates_without_changing_total(items_client):
    first_item = items_client.create_item({"title": "Блокнот"})
    second_item = items_client.create_item({"title": "Ручка"})
    assert first_item.status_code == 200, first_item.text
    assert second_item.status_code == 200, second_item.text
    expected_ids = {first_item.json()["id"], second_item.json()["id"]}

    first_page = items_client.list_items(skip=0, limit=1)
    second_page = items_client.list_items(skip=1, limit=1)
    assert first_page.status_code == 200, first_page.text
    assert second_page.status_code == 200, second_page.text

    first = first_page.json()
    second = second_page.json()
    assert len(first["data"]) == len(second["data"]) == 1
    assert first["count"] == second["count"] == 2

    returned_ids = {first["data"][0]["id"], second["data"][0]["id"]}
    assert returned_ids == expected_ids
    
    empty_page = items_client.list_items(skip=2, limit=1)
    assert empty_page.status_code == 200, empty_page.text
    
    body = empty_page.json()
    assert body["data"] == []
    assert body["count"] == 2
