
# QA-API-Testing-Python

A Python-based API Testing POC demonstrating REST API testing, CRUD operations, reusable API clients, Pytest automation and data-driven testing using JSON.

## Project Overview

This project demonstrates practical API testing using Python and the RESTful Booker API.

The objective is to build a lightweight API testing solution using Python Requests and Pytest, covering API execution, response validation, authentication, CRUD operations and data-driven automation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.15.1 | Programming language |
| Requests | HTTP API execution |
| Pytest | Test automation |
| JSON | External test data |
| Git | Version control |
| GitHub | Source code repository |
| RESTful Booker | Sample REST API |

## Current Implementation

### Phase 1: Python and Requests Fundamentals

- Configured an isolated Python virtual environment.
- Installed and integrated the Requests library.
- Executed GET requests against the RESTful Booker API.
- Explored HTTP status codes, headers, response bodies and response time.
- Parsed JSON responses into Python objects.
- Practised basic API request and response handling.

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
- Validated complete booking CRUD operations against RESTful Booker.
- Verified resource deletion using a subsequent GET request.
- Implemented session cleanup using `try/finally`.

### Phase 4: Pytest API Automation Integration

- Integrated the reusable API client with Pytest.
- Created a reusable `api_client` fixture.
- Implemented an `auth_headers` fixture for token-based authentication.
- Implemented GET tests for booking lists and individual bookings.
- Added negative testing for invalid booking IDs.
- Implemented POST tests for booking creation.
- Implemented PUT tests for complete booking updates.
- Implemented PATCH tests for partial booking updates.
- Implemented DELETE tests with deletion verification.
- Added test-data cleanup to POST, PUT and PATCH workflows.
- Validated fixture-based session cleanup.

### Phase 5: Data-Driven API Testing

- Created external JSON test data for booking scenarios.
- Implemented a reusable JSON reader using Python's built-in `json` module.
- Integrated external JSON data with Pytest.
- Implemented parameterized booking creation tests using `pytest.mark.parametrize`.
- Validated booking responses against input test data.
- Implemented automatic cleanup of test bookings.

## Current Pytest Test Coverage

| Test Scenario | Test Cases |
|---|---:|
| Retrieve booking list | 1 |
| Booking response validation | 1 |
| Retrieve booking by ID | 3 |
| Invalid booking ID | 1 |
| Create booking (POST) | 1 |
| Data-driven booking creation (JSON) | 2 |
| Delete booking (DELETE) | 1 |
| Update booking (PUT) | 1 |
| Partially update booking (PATCH) | 1 |
| **Total** | **12** |

## API Operations Coverage

| Operation | Validation |
|---|---|
| GET | Retrieve booking list and booking details |
| POST | Create booking |
| AUTH | Generate authentication token |
| PUT | Fully update booking |
| PATCH | Partially update booking |
| DELETE | Delete booking |
| GET after DELETE | Verify deletion |

## Project Structure

```text
QA-API-Testing-Python/
│
├── config/
│
├── logs/
│
├── reports/
│
├── schemas/
│
├── scripts/
│   ├── __init__.py
│   ├── first_api_request.py
│   └── test_api_client.py
│
├── src/
│   ├── __init__.py
│   │
│   ├── clients/
│   │   ├── __init__.py
│   │   └── api_client.py
│   │
│   ├── utilities/
│   │   ├── __init__.py
│   │   └── json_reader.py
│   │
│   └── validators/
│       └── __init__.py
│
├── test_data/
│   └── booking_data.json
│
├── tests/
│   ├── conftest.py
│   ├── test_booking.py
│   ├── test_booking_create.py
│   ├── test_booking_data_driven.py
│   ├── test_booking_delete.py
│   └── test_booking_update.py
│
├── .gitignore
└── README.md
```

## Environment Setup

### 1. Clone the Repository

```bash
git clone https://github.com/wadhwarochak/QA-API-Testing-Python.git

cd QA-API-Testing-Python
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

For Windows Git Bash:

```bash
source venv/Scripts/activate
```

### 4. Install Dependencies

```bash
python -m pip install requests pytest
```

## Test Execution

### Execute Complete Pytest Suite

```bash
python -m pytest -v
```

### Execute Individual Test Modules

```bash
python -m pytest tests/test_booking.py -v

python -m pytest tests/test_booking_create.py -v

python -m pytest tests/test_booking_data_driven.py -v

python -m pytest tests/test_booking_update.py -v

python -m pytest tests/test_booking_delete.py -v
```

### Execute Standalone API Client Workflow

```bash
python -m scripts.test_api_client
```

## Data-Driven Testing

External booking test data is maintained in:

```text
test_data/booking_data.json
```

The JSON reader is implemented in:

```text
src/utilities/json_reader.py
```

Pytest uses `pytest.mark.parametrize` to execute booking creation tests using multiple JSON records.

This approach separates test data from test logic and allows additional test scenarios to be introduced without duplicating test functions.

## Latest Verified Test Results

**Pytest Execution**

| Metric | Result |
|---|---:|
| Total tests | 12 |
| Passed | 12 |
| Failed | 0 |
| Execution time | 15.45 seconds |

**Data-Driven Testing**

| Metric | Result |
|---|---:|
| JSON records | 2 |
| Parameterized test cases | 2 |
| Passed | 2 |
| Failed | 0 |

*Results reflect the latest verified test execution.*

## Planned Enhancements

The following features are outside the current implementation and may be considered in future development:

- Additional JSON test scenarios.
- Response schema validation.
- Basic Python logging.
- Improved test configuration.
- Additional negative and boundary test cases.
- Basic test execution reporting.

## Project Status

**Current milestone: 50%**

Completed:
- Python Requests fundamentals.
- Pytest fundamentals.
- Reusable API client.
- CRUD API automation.
- JSON-based data-driven testing.

This project is intentionally maintained as a lightweight Python API Testing POC.

## Repository

GitHub: https://github.com/wadhwarochak/QA-API-Testing-Python
