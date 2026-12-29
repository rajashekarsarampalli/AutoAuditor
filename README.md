# AutoAuditer

A Python-based QA automation framework for testing
e-commerce user interfaces and REST APIs.

## Tech Stack

- Python
- Playwright
- Pytest
- Requests
- JSON Schema
- GitHub Actions
- Pytest HTML

## Features

- Positive and negative authentication testing
- Product sorting validation
- Shopping cart state validation
- Checkout form and order total validation
- REST API response validation
- JSON schema validation
- Duplicate product ID detection
- Page Object Model architecture
- Reusable fixtures and parameterized tests
- Automated HTML reports
- Failure screenshots and Playwright traces
- Continuous Integration using GitHub Actions

## Test Results

Latest verified CI execution:

| Metric | Result |
|---|---|
| Total tests | 26 |
| Passed | 26 |
| Failed | 0 |
| Pass rate | 100% |
| Execution time | 10 seconds |

## Architecture

AutoAuditer/
├── .github/workflows/
├── api/
├── pages/
├── tests/
├── conftest.py
├── pytest.ini
└── requirements.txt

## Installation

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## Running Tests

```bash
python -m pytest
```

Run browser tests in headed mode:

```bash
python -m pytest --headed
```

Run API tests independently:

```bash
python -m pytest tests/test_api_products.py
```

## Reports

HTML reports are generated in the reports directory.

Failure screenshots and traces are retained in
the test-results directory.

## Continuous Integration

GitHub Actions automatically installs dependencies,
executes tests and uploads test artifacts.

## Testing Targets

- SauceDemo: UI automation
- DummyJSON: REST API testing

These are independent public demonstration services.

## Purpose

Built to demonstrate practical software testing,
automation framework design, API validation and
continuous integration.