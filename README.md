# E-commerce API Test Automation Framework

This project demonstrates automated API testing for a sample e-commerce platform using Python, Pytest, and Requests.

## Features
- Automated REST API testing
- Product, user, and cart endpoint validation
- Status code checks
- Response structure validation
- Content-type validation
- Negative testing
- HTML test reporting

## Tools Used
- Python
- Pytest
- Requests
- pytest-html

## Test Coverage
- Products API
- Users API
- Carts API
- Response code validation
- Response payload validation
- Content-type checks
- Negative test scenarios
- Response-time checking through reusable helper utilities

## Project Structure
```text
ecommerce-api-test-framework
├── tests
│   ├── __init__.py
│   ├── test_products.py
│   ├── test_users.py
│   └── test_carts.py
├── utils
│   ├── __init__.py
│   ├── config.py
│   └── helpers.py
├── requirements.txt
├── README.md
└── report.html