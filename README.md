# Airspace Monitor

An application for monitoring airspace over a selected country in real time.

## Main Features
- Retrieving flight data via the OpenSky API.
- Automatic country coordinate detection via Nominatim.
- Aircraft sorting by altitude and filtering by parameters.
- Offline mode: Caching data in JSON when there is no internet connection.

## Technologies
- Python 3.13, Poetry (dependency management).
- Pytest (testing, 81%+ coverage).
- Mypy & Flake8 (strong typing and linting).

## Installation and Run
1. Install dependencies: `poetry install`
2. Run the application: `poetry run python main.py`
3. Run tests: `poetry run pytest`
