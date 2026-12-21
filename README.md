# Campus Information Explorer

A command-line Python app that retrieves fictional users from the
JSONPlaceholder API, searches them by name or city, shows the matches
and a count, and saves the results to JSON.

**Pair members:** Sheldon Jay L. Mosenabre and Ericwei F. Taguiam
**Python version:** 3.15.3

## Installation
1. Create a virtual environment: `python -m venv .venv`
2. Activate it (Command Prompt): `.venv\Scripts\activate.bat`
3. Install packages: `python -m pip install -r requirements.txt`

## Run the program
`python main.py`

## Run the tests
`python -m pytest -v`

## Example
Input: name `Leanne`, city left blank

Output:
1 match(es) found
Leanne Graham | Gwenborough
Saved to output/results.json

## Troubleshooting
- "No module named requests": activate `.venv` and reinstall packages.
- "Could not reach the server": check your internet connection.
- pytest finds 0 tests: run it from the project folder.