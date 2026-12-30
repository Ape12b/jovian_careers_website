# CareerConnect — Flask learning demo

This project follows an early careers-website tutorial using Flask, Bootstrap templates and a simple JSON feed. It contains four hard-coded sample jobs, not a database of real openings or a recruitment service. The review branch replaces a personal-email application link with a read-only fixture detail endpoint, labels the example records and defaults the development server to loopback/non-debug.

## Run locally

```bash
python -m venv .venv
# Activate the virtual environment for your shell.
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000/`; the routes are:

| Route | Response |
| --- | --- |
| `/` | HTML with fictional job fixtures |
| `/about` | Scope of the tutorial demo |
| `/jobs` | JSON list of all fixtures |
| `/jobs/1` | Single example JSON record; unknown IDs return JSON 404 |

Run `python -m unittest discover -s tests` to test the Flask routes without starting a web server.

## Existing deployment files

The repository has two legacy Azure Web App workflows triggered by pushes to `main`. A deployment may also use existing Azure resources or credentials. The changes are on a separate branch to avoid triggering those workflows. Confirm the status and ownership of the legacy cloud resources before merging, updating CI, or redeploying. No live cloud environment was modified.

## Next milestone

Keep this sample as a learning exercise, or turn it into a genuine read-only demo by defining a fixture schema and test cases for filters, pagination, empty results and accessible navigation. Do not collect or send real job applications without a proper data and privacy design.
