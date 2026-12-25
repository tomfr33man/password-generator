# Password Generator & Evaluator

A Python web application built with Streamlit for generating and evaluating passwords simply and securely.

> **Status:** Early development — initial project structure and interface stubs are in place.

## Current Status

### Implemented
- Basic Streamlit landing page (`app.py`) displaying the project title and welcome message.
- Python package structure (`src/__init__.py`).
- Configurable password generator function signature and docstring (`src/generator.py`), currently raising `NotImplementedError`.
- Virtual environment and dependency setup (`requirements.txt`, `.gitignore`).

### Planned / Not Yet Implemented
- Password generation logic in `generate_password()`.
- Password strength evaluation module.
- Interactive Streamlit controls wired to the generator and evaluator.
- Automated tests inside `tests/`.

## Project Structure

```text
password-generator/
├── src/
│   ├── __init__.py      # Package initialization
│   └── generator.py     # Password generator interface (stub)
├── tests/               # Reserved for upcoming tests
├── app.py               # Streamlit application entry point
├── requirements.txt     # Project dependencies
├── .gitignore           # Ignored local/environment files
└── README.md            # Project documentation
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

## Generator Interface

The current interface defined in `src/generator.py` is:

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
| `use_uppercase` | `bool` | `True` | Include uppercase letters. |
| `use_lowercase` | `bool` | `True` | Include lowercase letters. |
| `use_digits` | `bool` | `True` | Include numeric digits. |
| `use_symbols` | `bool` | `True` | Include special symbols. |

*Note: Calling `generate_password()` currently raises `NotImplementedError`.*

## Tech Stack

- **Python**
- **Streamlit** (`1.69.0`)
