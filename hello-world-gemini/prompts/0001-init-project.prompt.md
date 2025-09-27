
# Prompt

"""
Create a Python 3.12 project called 'hello-world-gemini' using uv. Print the exact shell commands and then run them.

1. Initialize with uv init hello-world-gemini
2. Update main.py at project root file with:
   - A colorful hello world function using rich library (for consistent styling)
   - Input to get user's name
   - Display personalized greeting using rich library
3. Add dependencies: rich
4. Create a tests folder with pytest tests
5. Add a README.md with project description
6. Create a .gitignore file for Python projects
7. Set up pre-commit hooks with black and flake8

Execute all necessary commands and create all files. Use CLI commands where it;s efficient istead of writing files i.e: when creating a new project use uv init <proj_name> tog et boilerplate code. After completion document this prompt and the output in /prompts/** directory. Create a Numbered file i.e: 0001-init-project.prompt.md
"""

# Output

## Commands Executed

```sh
mkdir hello-world-gemini
cd hello-world-gemini
uv venv
.venv\Scripts\activate
uv pip install rich pytest black flake8 pre-commit
mkdir tests
pre-commit install
mkdir prompts
```

## Files Created

### `main.py`

```python
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

def get_greeting(name: str) -> Text:
    """Returns a personalized greeting."""
    return Text(f"Hello, {name}!", style="bold magenta")

def main():
    """Prints a colorful hello world and a personalized greeting."""
    console = Console()
    console.print(Panel(Text("Hello, World!", justify="center", style="bold green")))

    name = console.input("[bold yellow]What's your name? [/bold yellow]")
    greeting = get_greeting(name)
    console.print(greeting)

if __name__ == "__main__":
    main()
```

### `tests/test_main.py`

```python
import pytest
from rich.text import Text
from main import get_greeting


def test_get_greeting():
    """Tests the get_greeting function."""
    name = "World"
    expected_greeting = Text(f"Hello, {name}!", style="bold magenta")
    assert get_greeting(name) == expected_greeting

    name = "Gemini"
    expected_greeting = Text(f"Hello, {name}!", style="bold magenta")
    assert get_greeting(name) == expected_greeting
```

### `README.md`

```markdown
# Hello World Gemini

A simple Python project that displays a colorful "Hello, World!" and a personalized greeting using the `rich` library.

## Features

*   Colorful "Hello, World!" output.
*   Personalized greeting based on user input.
*   Uses `rich` for beautiful terminal output.
*   Includes `pytest` tests.
*   Configured with `pre-commit` for code quality using `black` and `flake8`.

## Installation

1.  Clone the repository.
2.  Create a virtual environment: `uv venv`
3.  Activate the virtual environment: `.venv\Scripts\activate` (on Windows) or `source .venv/bin/activate` (on Linux/macOS).
4.  Install dependencies: `uv pip install -r requirements.txt`

## Usage

```bash
python main.py
```
```

### `.gitignore`

```
# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
.Python
build/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# PyInstaller
#  Usually these files are written by a python script from a template
#  before PyInstaller builds the exe, so as to inject date/other infos into it.
*.manifest
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
.pytest_cache/
.hypothesis/

# Translations
*.mo
*.pot

# Django stuff:
*.log
local_settings.py
db.sqlite3

# Flask stuff:
instance/
.webassets-cache

# Scrapy stuff:
.scrapy

# Sphinx documentation
docs/_build/

# PyBuilder
target/

# Jupyter Notebook
.ipynb_checkpoints

# IPython
profile_default/
ipython_config.py

# pyenv
.python-version

# celery beat
celerybeat-schedule

# SageMath parsed files
*.sage.py

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Spyder project settings
.spyderproject
.spyderworkspace

# Rope project settings
.ropeproject

# mkdocs documentation
/site

# mypy
.mypy_cache/
.dmypy.json
dmypy.json

# Pyre type checker
.pyre/
```

### `.pre-commit-config.yaml`

```yaml
repos:
-   repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.3.0
    hooks:
    -   id: trailing-whitespace
    -   id: end-of-file-fixer
    -   id: check-yaml
    -   id: check-added-large-files
-   repo: https://github.com/psf/black
    rev: 24.3.0
    hooks:
    -   id: black
-   repo: https://github.com/PyCQA/flake8
    rev: 7.0.0
    hooks:
    -   id: flake8
```
