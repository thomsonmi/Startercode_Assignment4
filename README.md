# Movie Ticket Booking System

- **Course:** CSCN73010 – Software Quality III: Build and Release (Fall 2026)
- **Assignment:** Assignment 4
- **Author:** Michael Thomson

## Overview
A distributable Python package implementing a Movie Ticket Booking System with core domain logic (`Movie`, `Customer`, `BookingSystem`), a CLI entry point (`movie-booking`), an Application Driver Layer (`BookingDriver`), and automated Given/When/Then acceptance tests.

## Project Structure
```text
├── drivers/
│   └── booking_driver.py           # Application Driver separating test intent from domain logic
├── src/
│   └── movie_booking/
│       ├── __init__.py
│       ├── booking_system.py       # Business rules and ticket booking validation
│       ├── cli.py                  # Console script entry point
│       ├── customer.py             # Customer model
│       └── movie.py                # Movie and seat inventory model
├── tests/
│   ├── acceptance/
│   │   └── acceptance_scenarios.md # Given/When/Then acceptance criteria
│   └── unit/
│       └── test_booking.py         # Unit and automated acceptance tests
├── pyproject.toml                  # Package metadata, entry points, and pytest config
└── README.md
```

## Task 1: Packaging, Clean Installation & Execution

1. **Build the Source Distribution (`.tar.gz`) and Wheel (`.whl`):**
   ```bash
   pip install build
   python -m build
   ```
   This generates `dist/movie_booking_system-1.0.0.tar.gz` and `dist/movie_booking_system-1.0.0-py3-none-any.whl`.

2. **Install and run inside a clean virtual environment:**
   * **Windows (PowerShell):**
     ```powershell
     python -m venv clean_env
     .\clean_env\Scripts\Activate.ps1
     pip install dist\movie_booking_system-1.0.0-py3-none-any.whl
     movie-booking
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv clean_env
     source clean_env/bin/activate
     pip install dist/movie_booking_system-1.0.0-py3-none-any.whl
     movie-booking
     ```

## Task 2: Automated Acceptance & Unit Testing
Run all unit tests and Given/When/Then acceptance tests through `pytest`:

```bash
pip install pytest
python -m pytest -v
```