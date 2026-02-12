## Run the Playwright test (quick setup)

This repository includes a Playwright test driven by pytest. The steps below will get you up and running locally.

### 1) Create a Python virtual environment

Create a local virtual environment named `.venv` in the project root:

```bash
python3 -m venv .venv
# or if your system uses `python` for Python 3:
# python -m venv .venv
```

### 2) Activate the virtual environment

Activate the venv in your shell before installing packages or running tests:

```bash
source .venv/bin/activate
```

After activation your prompt should show the `(.venv)` prefix.

### 3) Install Playwright

Install the Python Playwright package:

```bash
pip install --upgrade pip
pip install playwright
```

### 4) Install pytest-playwright

Install the pytest integration so you can run Playwright tests with pytest:

```bash
pip install pytest-playwright
```

### 5) Install the Chromium browser used for testing

Install the browser binaries that Playwright will control. For most platforms:

```bash
playwright install chromium
```

If you're running on Linux in an environment that may be missing system libraries, run the variant that installs recommended dependencies as well:

```bash
playwright install chromium --with-deps
```

If the `playwright` command isn't available, make sure the virtualenv is activated. You can also run the installer via Python's module interface:

```bash
python -m playwright install chromium
```

### 6) Run the test with a visible (headed) browser

Run the test suite with a visible browser window (useful for debugging):

```bash
pytest --headed
```

To run headless (no visible browser), omit `--headed`:

```bash
pytest
```

## Notes & troubleshooting

- If the commands fail, confirm the virtual environment is active (look for `(.venv)` in your prompt).
- If `playwright` is not found after activation, try `python -m playwright ...` instead.
- Consider adding `.venv/` to your `.gitignore` so the virtual environment is not committed.

