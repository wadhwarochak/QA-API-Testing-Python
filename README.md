
# QA-API-Testing-Python

Python API Automation Framework using Requests and Pytest, with planned Docker, Allure Reporting and GitHub Actions CI/CD integration.

## Implemented Technologies

- Python 3.15.1
- Requests
- Pytest
- RESTful Booker API
- Git and GitHub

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
- Implemented token-based API authentication.
- Validated complete booking CRUD operations.
- Implemented session cleanup using `try/finally`.

### Phase 4: Pytest API Automation Integration
- Integrated the reusable API client with Pytest.
- Created reusable `api_client` and `auth_headers` fixtures.
- Implemented GET tests for booking lists and individual bookings.
- Added negative testing for invalid booking IDs.
- Implemented POST tests for booking creation.
- Implemented PUT tests for complete booking updates.
- Implemented PATCH tests for partial booking updates.
- Implemented DELETE tests with deletion verification.
- Added test-data cleanup to POST, PUT and PATCH workflows.
- Validated fixture-based session cleanup.

## Current Pytest Test Coverage

| Test Scenario | Test Cases |
|---|---:|
| Retrieve booking list | 1 |
| Booking response validation | 1 |
| Retrieve booking by ID | 3 |
| Invalid booking ID | 1 |
| Create booking (POST) | 1 |
| Delete booking (DELETE) | 1 |
| Update booking (PUT) | 1 |
| Partially update booking (PATCH) | 1 |
| **Total** | **10** |

## API Client Integration Coverage

| Operation | Validation |
|---|---|
| GET | Retrieve booking list and details |
| POST | Create booking |
| AUTH | Generate authentication token |
| PUT | Fully update booking |
| PATCH | Partially update booking |
| DELETE | Delete booking |
| GET after DELETE | Verify deletion |

## Project Structure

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
│   ├── conftest.py
│   ├── test_booking.py
│   ├── test_booking_create.py
│   ├── test_booking_delete.py
│   └── test_booking_update.py
├── .gitignore
└── README.md
```

## Execution

Activate the virtual environment:

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
python -m pip install requests pytest
```

Execute the complete Pytest suite:

```bash
python -m pytest -v
```

Execute the standalone API client workflow:

```bash
python -m scripts.test_api_client
```

## Latest Verified Results

### Pytest Suite
- Total tests: 10
- Passed: 10
- Failed: 0
- Execution time: 11.82 seconds

### API Client Integration
- GET: Passed
- POST: Passed
- Authentication: Passed
- PUT: Passed
- PATCH: Passed
- DELETE: Passed
- GET after DELETE: Passed
- Session cleanup: Passed

*Note: Pytest and standalone integration results are separate execution workflows.*

## Planned Enhancements

- JSON and CSV test data
- YAML-based configuration
- JSON Schema and Pydantic validation
- Python logging
- Allure reporting
- Docker and Docker Compose
- GitHub Actions CI/CD
- Ruff, pytest-xdist and pytest-cov
- Email notifications
