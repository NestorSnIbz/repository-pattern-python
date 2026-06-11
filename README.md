# The Repository Pattern in Python

This repository accompanies the article **"The Repository Pattern: A Cleaner Way to Access Data"**.

It contains a small Python example that shows how to separate business rules from persistence concerns by introducing a Repository layer. The goal is to keep the domain and service logic independent from storage details while making the code easier to test, maintain, and evolve.

## What This Example Demonstrates

- A `Product` domain model with business behavior
- An abstract `ProductRepository` contract
- An in-memory repository used in unit tests
- A SQLite-backed repository used in the demo application
- A `ProductService` that depends only on the repository interface

This mirrors the core idea from the article: the business layer should not care whether the data comes from SQLite, PostgreSQL, MongoDB, an API, or any other source.

## Repository Structure

```text
repository/
|-- domain/
|   `-- product.py
|-- repositories/
|   |-- base.py
|   |-- in_memory.py
|   `-- sqlite_repository.py
|-- services/
|   `-- product_service.py
|-- tests/
|   `-- test_product_service.py
|-- main.py
|-- README.md
`-- requirements.txt
```

## How The Example Maps To The Article

- `domain/product.py`: the domain model
- `repositories/base.py`: the repository interface
- `repositories/in_memory.py`: the in-memory implementation for tests
- `repositories/sqlite_repository.py`: the concrete persistence implementation
- `services/product_service.py`: business logic that depends on the abstraction
- `tests/test_product_service.py`: unit tests that run without a real database
- `main.py`: a simple usage demo with SQLite

## Requirements

- Python 3.10 or newer

Install the project dependencies:

```bash
pip install -r requirements.txt
```

## Run The Tests

The tests use the in-memory repository, which makes them fast and isolated from database setup.

```bash
python -m pytest -q
```

## Run The Demo

The demo script uses the SQLite repository implementation:

```bash
python main.py
```

When executed, it:

- creates a local `store.db` database if it does not exist
- inserts sample products
- lists products that are in stock
- applies a discount to all stored products

## Example Output

On a fresh database, the output is similar to:

```text
Available products: 2
  - Laptop Pro: $1299.99
  - Wireless Mouse: $29.99

After applying a 15% discount:
  - Laptop Pro: $1104.99
  - Wireless Mouse: $25.49
```

## Important Note About `store.db`

`main.py` always inserts sample products into the same SQLite database file. If you run the demo multiple times, records accumulate and previously saved products may be discounted again.

If you want to reproduce the fresh output shown in the article, delete `store.db` before running the demo again.

## Why This Matters

This example is intentionally small, but it highlights the main benefits of the Repository Pattern:

- **Decoupling**: business logic does not depend on a specific database
- **Testability**: the repository can be replaced with an in-memory implementation
- **Consistency**: data access logic stays centralized
- **Flexibility**: persistence mechanisms can change without rewriting the service layer
