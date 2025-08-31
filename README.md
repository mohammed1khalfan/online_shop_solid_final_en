# Online Shop Example (SOLID Principles)

This project demonstrates an online shopping system with a **bad initial design** and a **refactored design** using SOLID principles.

## Features
- Add products to a cart
- Calculate total price
- Apply discounts
- Multiple payment methods (Credit Card, PayPal, Crypto)

## Structure
- `bad_design/` → Bad example (SRP/OCP/DIP violations)
- `solid_design/` → Refactored code (SOLID applied)
- `tests/` → Unit tests with pytest
- `.github/workflows/ci.yml` → GitHub Actions workflow

## Run Locally
```bash
pip install -r requirements.txt
pytest -q
```
