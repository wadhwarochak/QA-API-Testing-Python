# QA-API-Testing-Python

Python API Automation Framework using Pytest, Requests, Docker, Allure Reporting and GitHub Actions CI/CD.

## Current Implementation

### Phase 1: Python and Requests Fundamentals
- Configured an isolated Python virtual environment.
- Integrated the Requests library.
- Executed GET requests against the RESTful Booker API.
- Explored HTTP status codes, headers, response bodies and response time.
- Parsed JSON responses into Python objects.

### Phase 2: Pytest Fundamentals
- Implemented automated API tests using Pytest.
- Practised assertions and failure analysis.
- Implemented reusable fixtures.
- Explored fixture execution and lifecycle.
- Practised parametrized testing with multiple booking IDs.
- Implemented setup and teardown using fixture `yield`.

### Phase 3: Reusable API Client and CRUD Operations
- Designed a reusable API client using Python classes.
- Implemented centralized HTTP request handling.
- Integrated `requests.Session()` for connection reuse.
- Implemented reusable GET, POST, PUT, PATCH and DELETE methods.
- Implemented API authentication using token-based authentication.
- Validated complete booking CRUD operations against RESTful Booker.
- Verified resource deletion using a subsequent GET request.
- Implemented session cleanup using `try/finally`.

### Current Pytest Test Coverage

| Test Scenario | Test Cases |
|---|---:|
| Retrieve booking list | 1 |
| Booking response validation | 1 |
| Retrieve booking by ID | 3 |
| **Total** | **5** |

### API Client Integration Coverage

| Operation | Validation |
|---|---|
| GET | Retrieve booking list |
| POST | Create booking |
| AUTH | Generate authentication token |
| PUT | Fully update booking |
| PATCH | Partially update booking |
| DELETE | Delete booking |
| GET after DELETE | Verify deletion |

### Project Structure

```text
QA-API-Testing-Python/
├── config/
├── logs/
├── reports/
├── schemas/
├── scripts/
│   ├── __init__.py
│   ├── first_api_request.py
│   └── test_api_client.py
├── src/
│   ├── __init__.py
│   ├── clients/
│   │   ├── __init__.py
│   │   └── api_client.py
│   ├── utilities/
│   │   └── __init__.py
│   └── validators/
│       └── __init__.py
├── test_data/
├── tests/
│   └── test_booking.py
├── .gitignore
└── README.md
```

### Execution

Activate the virtual environment:

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
python -m pip install requests pytest
```

Execute Pytest tests:

```bash
python -m pytest -v
```

Execute the API client integration workflow:

```bash
python -m scripts.test_api_client
```

### Latest Verified Results

**Pytest suite**
- Total tests: 5
- Passed: 5
- Failed: 0

**API client integration**
- GET: Passed
- POST: Passed
- Authentication: Passed
- PUT: Passed
- PATCH: Passed
- DELETE: Passed
- GET after DELETE: Passed
- Session cleanup: Passed

*Note: Pytest and standalone integration results are separate execution workflows.*
