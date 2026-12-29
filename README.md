# QA API Testing with Python

A practical API testing POC using Python, Requests, and Pytest. This project demonstrates API testing fundamentals, reusable API methods, CRUD operations, authentication, data-driven testing, and response validation using the RESTful Booker API.

## Tech Stack

- Python 3.15.1
- Requests
- Pytest
- JSON
- RESTful Booker API

## Project Progress

| Milestone | Implementation |
|---|---|
| 10% | Python Requests fundamentals |
| 20% | Pytest fundamentals |
| 30% | Reusable API client and CRUD methods |
| 40% | Pytest CRUD automation |
| 50% | JSON-driven data testing |
| 60% | Reusable API response validation |

## Project Structure

```text
QA-API-Testing-Python/
│
├── src/
│   ├── clients/
│   │   └── api_client.py
│   ├── utilities/
│   │   └── json_reader.py
│   └── validators/
│       └── booking_validator.py
│
├── tests/
│   ├── conftest.py
│   ├── test_booking.py
│   ├── test_booking_create.py
│   ├── test_booking_delete.py
│   ├── test_booking_update.py
│   ├── test_booking_data_driven.py
│   └── test_booking_validator.py
│
├── test_data/
│   └── booking_data.json
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Implemented Features

### 1. API Client
- Reusable API client using Python Requests.
- Supports GET, POST, PUT, PATCH, and DELETE.
- Uses a reusable Requests session.

### 2. Pytest Automation
- Automated API test cases using Pytest.
- Fixtures for API client setup and authentication.
- Parameterized tests for booking IDs.

### 3. CRUD Testing
- Create booking.
- Retrieve booking.
- Update booking using PUT and PATCH.
- Delete booking.
- Verify deleted booking responses.

### 4. Authentication
- Token-based authentication.
- Reusable authentication fixture.
- Authenticated booking operations.

### 5. Data-Driven Testing
- External JSON test data.
- Parameterized booking creation tests.
- Multiple booking records tested using the same test function.

### 6. API Response Validation
- Reusable booking list validation.
- Reusable booking details validation.
- Required field validation.
- Data type validation.
- Negative tests for invalid response structures, missing fields, and incorrect data types.

## Setup

Clone the repository:

```bash
git clone https://github.com/wadhwarochak/QA-API-Testing-Python.git
cd QA-API-Testing-Python
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it in Git Bash:

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Run a specific test file:

```bash
python -m pytest tests/test_booking.py -v
```

## Latest Test Results

**Total tests: 15**

**Passed: 15**

**Failed: 0**

## Project Scope

This is a hands-on API testing proof of concept focused on practical Python and Pytest skills. The goal is to demonstrate core API automation concepts through a simple, maintainable project.

## Repository

[GitHub – QA-API-Testing-Python](https://github.com/wadhwarochak/QA-API-Testing-Python)