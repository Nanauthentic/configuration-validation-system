# Config Validator

This is a small Python + FastAPI tool I built to validate configuration files.  
It checks JSON files for missing or invalid fields and creates a simple HTML report.  
I mainly made this project to practice testing and validation workflows, similar to what real QA tools do.

---

## Project Overview

Goal:  
Automatically verify system configuration files and catch issues early.

Features:
- Validate JSON structure and field types  
- Detect missing or incorrect fields (like `service.name`, `database.port`)  
- Handle bad or empty JSON files without crashing  
- Generate both JSON and HTML summary reports  
- Test configurations directly from a FastAPI endpoint (`/docs`)

---

## Project Structure

```
python_config_validator/
│
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── validators.py    # Validation logic
│   └── schemas.py       # Data models using Pydantic
│
├── examples/            # Test config files
├── tests/
│   └── test_runner.py   # Runs batch tests and creates reports
├── reports/             # Generated test reports
└── requirements.txt     # Dependencies
```

---

## How to Run

1. **Create and activate a virtual environment**
   ```bash
   cd "/Users/nana/Downloads/CODE/python_config_validator"
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the FastAPI server**
   ```bash
   uvicorn app.main:app --reload
   ```
   Then open the local docs page:  
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)  
   You can paste a JSON config there to test it directly.

4. **Run all test cases**
   ```bash
   export PYTHONPATH=$(pwd)
   python tests/test_runner.py
   ```
   Reports will be saved under the `reports/` folder.

---

## Debugging Notes

1. **JSONDecodeError**  
   Happened because one of the `.json` files was empty.  
   I fixed it by adding a `try/except` so the test runner can skip bad files and still finish.

2. **Missing service.name not detected**  
   Initially, the validator didn’t check for `service.name`.  
   I changed the rule so that if `service` exists, the name must be non-empty (1–32 chars).

These fixes made the tool more robust and realistic for real QA scenarios.

---

## Useful Commands

| Action | Command |
|--------|----------|
| Start API | `uvicorn app.main:app --reload` |
| Run tests | `export PYTHONPATH=$(pwd) && python tests/test_runner.py` |
| View reports | `open reports` |
| Activate venv | `source .venv/bin/activate` |
