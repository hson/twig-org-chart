import sqlite3
from unittest.mock import patch

import pytest

from data_access import EMPLOYEES_TABLE_SCHEMA
from server import app


@pytest.fixture
def sample_nodes():
    return [
        {
            "id": "root_team",
            "name": "Example Organization",
            "head": "Executive Lead",
            "members": ["Member 1", "Member 2", "Member 3"],
            "parentId": None,
        },
        {
            "id": "team_alpha",
            "name": "Team Alpha",
            "head": "",
            "members": [],
            "parentId": "root_team",
        },
    ]


@pytest.fixture
def client(tmp_path):
    app.config["TESTING"] = True
    app.config["DB_FILE"] = str(tmp_path / "test_org_chart.db")
    with app.test_client() as test_client:
        yield test_client


def _post_nodes(client, nodes):
    return client.post("/update_employees", json=nodes)


def test_empty_db_is_seeded_on_first_read(client):
    response = client.get("/employees")
    assert response.status_code == 200
    nodes = response.get_json()
    assert len(nodes) > 0
    assert any(node["id"] == "org_root" for node in nodes)


@pytest.mark.parametrize(
    "payload,error_fragment",
    [
        ({"not": "a list"}, "Payload must be a list of nodes"),
        ([1], "Node at index 0 must be an object"),
        ([{"name": "No Id"}], "missing required field: id"),
        ([{"id": "no_name"}], "missing required field: name"),
        ([{"id": "bad_members", "name": "Bad Members", "members": "oops"}], 'field "members" must be a list'),
    ],
)
def test_validation_errors(client, payload, error_fragment):
    response = client.post("/update_employees", json=payload)
    assert response.status_code == 400
    assert error_fragment in response.get_json()["error"]


@pytest.mark.parametrize(
    "payload,error_fragment",
    [
        (
            [
                {"id": "root", "name": "Root", "parentId": None, "members": []},
                {"id": "child", "name": "Child", "parentId": "missing", "members": []},
            ],
            'references missing parent',
        ),
        (
            [
                {"id": "same", "name": "Self Parent", "parentId": "same", "members": []},
            ],
            'cannot have itself as parent',
        ),
        (
            [
                {"id": "a", "name": "A", "parentId": "b", "members": []},
                {"id": "b", "name": "B", "parentId": "a", "members": []},
            ],
            'Cycle detected',
        ),
        (
            [
                {"id": "dup", "name": "D1", "parentId": None, "members": []},
                {"id": "dup", "name": "D2", "parentId": None, "members": []},
            ],
            'Duplicate node id values are not allowed',
        ),
    ],
)
def test_graph_integrity_validation_errors(client, payload, error_fragment):
    response = client.post("/update_employees", json=payload)
    assert response.status_code == 400
    assert error_fragment in response.get_json()["error"]


def test_update_and_read_roundtrip(client, sample_nodes):
    update_response = _post_nodes(client, sample_nodes)
    assert update_response.status_code == 200
    assert update_response.get_json()["status"] == "ok"

    read_response = client.get("/employees")
    assert read_response.status_code == 200
    returned = {node["id"]: node for node in read_response.get_json()}
    assert set(returned.keys()) == {"root_team", "team_alpha"}
    assert returned["root_team"]["members"] == ["Member 1", "Member 2", "Member 3"]
    assert returned["team_alpha"]["parentId"] == "root_team"


def test_update_replaces_previous_dataset(client, sample_nodes):
    first_write = _post_nodes(client, sample_nodes)
    assert first_write.status_code == 200

    replacement = [
        {
            "id": "replacement_root",
            "name": "Replacement Root",
            "head": "Owner",
            "members": [],
            "parentId": None,
        }
    ]
    second_write = _post_nodes(client, replacement)
    assert second_write.status_code == 200

    read_response = client.get("/employees")
    assert read_response.status_code == 200
    nodes = read_response.get_json()
    assert len(nodes) == 1
    assert nodes[0]["id"] == "replacement_root"


def test_unicode_characters_are_preserved(client):
    payload = [
        {
            "id": "test",
            "name": "Áccentéd Näme",
            "head": "Léäd Role",
            "members": ["Mémber Å", "Mémber Ö", "Mémber É"],
            "parentId": None,
        }
    ]

    write_response = _post_nodes(client, payload)
    assert write_response.status_code == 200

    read_response = client.get("/employees")
    assert read_response.status_code == 200
    node = read_response.get_json()[0]
    assert node["name"] == "Áccentéd Näme"
    assert node["members"] == ["Mémber Å", "Mémber Ö", "Mémber É"]


def test_raw_json_roundtrip_preserves_extra_fields(client):
    payload = [
        {
            "id": "x1",
            "name": "Node X",
            "head": "Lead",
            "members": [],
            "parentId": None,
            "tags": ["extra"],
            "_expanded": True,
        }
    ]

    write_response = _post_nodes(client, payload)
    assert write_response.status_code == 200

    read_response = client.get("/employees")
    assert read_response.status_code == 200
    node = read_response.get_json()[0]
    assert node["tags"] == ["extra"]
    assert node["_expanded"] is True


def test_corrupt_raw_json_falls_back_to_columns(client):
    db_file = app.config["DB_FILE"]
    conn = sqlite3.connect(db_file)
    try:
        conn.execute(EMPLOYEES_TABLE_SCHEMA)
        conn.execute(
            """
            INSERT INTO employees (id, parentId, name, size, head, members, raw_json)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "fallback_node",
                None,
                "Fallback Node",
                130,
                "Fallback Lead",
                '["One","Two"]',
                "{bad json",
            ),
        )
        conn.commit()
    finally:
        conn.close()

    response = client.get("/employees")
    assert response.status_code == 200
    node = next(n for n in response.get_json() if n["id"] == "fallback_node")
    assert node["name"] == "Fallback Node"
    assert node["members"] == ["One", "Two"]


def test_read_db_error_returns_500(client):
    with patch("server.sqlite3.connect", side_effect=sqlite3.Error("db down")):
        response = client.get("/employees")
    assert response.status_code == 500
    assert response.get_json()["error"] == "Unable to read employee data"


def test_write_db_error_returns_500(client, sample_nodes):
    with patch("server.sqlite3.connect", side_effect=sqlite3.Error("db down")):
        response = _post_nodes(client, sample_nodes)
    assert response.status_code == 500
    assert response.get_json()["error"] == "Unable to write employee data"


def test_root_route_returns_html(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "<html>" in response.get_data(as_text=True).lower()


def test_root_route_missing_file_returns_404(client):
    with patch("builtins.open", side_effect=FileNotFoundError("missing file")):
        response = client.get("/")
    assert response.status_code == 404
    assert response.get_json()["error"] == "org_chart.html not found"
