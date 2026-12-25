# Password Generator & Evaluator

A Python web application built with Streamlit for generating and evaluating passwords simply and securely.

> **Status:** In development — the password generator module and its unit test suite are implemented; the strength evaluator and interactive Streamlit UI are planned next.

## Current Status

### Implemented
- Cryptographically secure password generator (`src/generator.py`) using Python's `secrets` module:
  - Guarantees at least one character from each enabled category (`uppercase`, `lowercase`, `digits`, `symbols`).
  - Shuffles generated characters with `secrets.SystemRandom().shuffle`.
  - Validates parameters and raises `ValueError` for invalid inputs.
- Unit test suite (`tests/unit/test_generator.py`) using `pytest` (28 tests covering defaults, valid lengths, isolated/combined character sets, boundary conditions, validation errors, and output variation).
- Basic Streamlit landing page (`app.py`) displaying the project title and welcome message.
- Python package structure (`src/__init__.py`).
- Virtual environment and dependency setup (`requirements.txt`, `.gitignore`).

### Planned / Not Yet Implemented
- Password strength evaluation module.
- Interactive Streamlit controls wired to the generator and evaluator.

## Project Structure

```text
password-generator/
├── src/
│   ├── __init__.py          # Package initialization
│   └── generator.py         # Cryptographically secure password generator
├── tests/
│   └── unit/
│       └── test_generator.py  # Unit tests for generate_password()
├── app.py                   # Streamlit application entry point
├── requirements.txt         # Project dependencies
├── .gitignore               # Ignored local/environment/cache files
└── README.md                # Project documentation
```

## Getting Started

### Prerequisites
- Python 3.x

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/tomfr33man/password-generator.git
   cd password-generator
   ```

2. Create and activate a virtual environment:
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

## Running Tests

`pytest` is used for unit testing and is not currently listed in `requirements.txt`. Install it in your virtual environment before running the suite:

```bash
pip install pytest
pytest -v
```

On Windows (without activating the virtual environment):

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## Generator Interface

Defined in `src/generator.py`:

```python
generate_password(
    length: int = 16,
    use_uppercase: bool = True,
    use_lowercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str
```

| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `length` | `int` | `16` | Number of characters in the generated password. |
| `use_uppercase` | `bool` | `True` | Include uppercase letters (`string.ascii_uppercase`). |
| `use_lowercase` | `bool` | `True` | Include lowercase letters (`string.ascii_lowercase`). |
| `use_digits` | `bool` | `True` | Include numeric digits (`string.digits`). |
| `use_symbols` | `bool` | `True` | Include special symbols (`string.punctuation`). |

### Validation & Behavior
- Uses `secrets.choice` and `secrets.SystemRandom().shuffle` for cryptographically secure randomness.
- Guarantees at least one character from each enabled category.
- Raises `ValueError` if:
  - `length <= 0`
  - No character category is selected
  - `length` is smaller than the number of selected categories

## Tech Stack

- **Python** (`secrets`, `string`)
- **Streamlit** (`1.69.0`)
- **pytest** (`9.2.0`)
