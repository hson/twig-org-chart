# Org Chart Editor

Generic, shareable org-chart editor built with Flask + SQLite + D3 Org Chart.

## What This Project Is

This app lets you visualize and edit hierarchical teams in a browser.

- Interactive org chart (pan, zoom, fit, expand/collapse)
- Add, edit, and delete nodes
- Inline persistence to SQLite
- Export as SVG or image

The repository is now generalized:

- No organization-specific runtime data is required.
- Empty databases are seeded with generated example data.
- UI defaults and examples are neutral and reusable.

## Tech Stack

- Backend: Flask
- Data store: SQLite
- Frontend: HTML/CSS/JavaScript + [d3-org-chart](https://github.com/bumbeishvili/org-chart)
- Testing: pytest

## Main Files

- `server.py`: Flask routes/controllers
- `data_access.py`: SQLite schema and persistence layer
- `validation.py`: request payload and graph integrity validation
- `sample_data.py`: deterministic sample-data generator
- `org_chart.html`: chart UI, interaction logic, modal editing
- `org_chart.db`: SQLite database
- `test_file_operations.py`: API/data-layer tests

## Quick Start

Use existing virtualenv in this repo:

```bash
./bin/pip install -r requirements.txt
./bin/python server.py
```

Open:

- `http://127.0.0.1:5001`

## API

### `GET /`

Returns the main UI page.

### `GET /employees`

Returns all chart nodes as JSON.

### `POST /update_employees`

Replaces all nodes transactionally.

Payload rules:

- Must be a JSON array
- Each node must include:
  - `id` (non-empty)
  - `name` (non-empty)
- If present, `members` must be an array

Responses:

- `200 { "status": "ok" }`
- `400 { "error": "..." }` (validation)
- `500 { "error": "..." }` (database read/write failure)

## Data Model

Table: `employees`

```sql
CREATE TABLE IF NOT EXISTS employees (
    id TEXT PRIMARY KEY,
    parentId TEXT,
    name TEXT,
    size INTEGER,
    head TEXT,
    members TEXT,
    raw_json TEXT
);
```

Notes:

- `members` is serialized JSON text.
- `raw_json` preserves the full node object so extra fields round-trip correctly.

## Generated Example Data

When the database is empty, the server seeds it automatically from `sample_data.py`.

The generated sample chart is deterministic and contains neutral placeholder teams and members.

## UI Behavior

- Single-click selects a node.
- Double-click opens the edit modal.
- Members are edited via chips:
  - Type and press `Enter` or `,`
  - Paste comma/newline-separated values
  - Remove chips with `×`
- Node height auto-expands to avoid text overflow.
- Chart viewport is container-bound with consistent clipping margins.

## Tests

Run Python/API tests:

```bash
pytest -q
```

Run frontend helper tests (Node built-in test runner):

```bash
node --test tests/js/helpers.test.mjs
```

Coverage includes:

- SQLite read/write roundtrip
- Validation errors
- Unicode handling
- Database failure handling
- Preservation of extra fields via `raw_json`

## Optional: Reseed Local DB With Fresh Example Data

You can reset your local DB data with:

```bash
./bin/python seed_example_data.py
```

## Known Limitations

- `POST /update_employees` is full-replace (simple but not optimized for concurrent edits)
- No auth/authz
- No graph-level integrity checks yet (cycle/orphan prevention)
- Flask development server configuration

## Suggested Next Steps

1. Add graph integrity validation
2. Add revision/version history for safer concurrent edits
3. Split frontend JS into modules
4. Add import/export endpoints for JSON/CSV
