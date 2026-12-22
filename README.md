# QA-API-Testing-Python
Python API Automation Framework using Pytest, Requests, Docker, Allure Reporting and GitHub Actions CI/CD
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

### Current Test Coverage

| Test Scenario | Test Cases |
|---|---:|
| Retrieve booking list | 1 |
| Booking response validation | 1 |
| Retrieve booking by ID | 3 |
| **Total** | **5** |

### Execution

Activate the virtual environment:

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
python -m pip install requests pytest
```

Execute tests:

```bash
python -m pytest -v
```

### Current Execution Result

- Total tests: 5
- Passed: 5
- Failed: 0

