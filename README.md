# Python Command-Line Calculator

A robust command-line calculator built with Python, featuring a REPL interface, input validation, error handling, and 100% test coverage enforced by GitHub Actions.

## Setup

1. Clone the repository:
   git clone https://github.com/YOUR_USERNAME/python-calculator
   cd python-calculator

2. Create and activate a virtual environment:
   python -m venv venv
   source venv/Scripts/activate

3. Install dependencies:
   pip install pytest pytest-cov

## Usage

Run the calculator:
   python main.py

- Select an operation by entering 1, 2, 3, or 4
- Enter the two numbers when prompted
- Type q to quit

## Operations

- 1: Addition
- 2: Subtraction
- 3: Multiplication
- 4: Division (handles division by zero)

## Running Tests

Run all tests with coverage:
   pytest --cov=calculator tests/ -v

## Project Structure

python-calculator/
├── calculator/
│   ├── __init__.py
│   ├── operations.py
│   └── repl.py
├── tests/
│   ├── __init__.py
│   └── test_operations.py
├── main.py
└── README.md

## Repository
View the full project here:
https://github.com/mj464-bit/python-calculator/tree/main