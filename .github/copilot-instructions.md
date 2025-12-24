# Python Learning Project - AI Coding Instructions

## Project Overview
Personal Python learning workspace containing utility scripts. Current focus: web scraping and file downloads.

## Environment Setup
- **Python Environment**: Uses `.venv` virtual environment (already configured)
- **Activation**: Not needed - VS Code auto-activates; terminal commands use `.venv/Scripts/python.exe`
- **Dependencies**: Install via `pip install <package>` - the venv is already active in terminals

## Script Architecture Pattern
Scripts follow a functional, single-file design:

```python
# 1. Module docstring explaining purpose
# 2. Imports (requests, beautifulsoup4, pathlib, etc.)
# 3. Configuration constants (URLs, paths, headers)
# 4. Helper functions with docstrings
# 5. main() orchestration function
# 6. if __name__ == "__main__": guard
```

See `download_observer_crosswords.py` for the reference implementation.

## Web Scraping Conventions
Based on `download_observer_crosswords.py`:

- **Headers**: Always include User-Agent in HEADERS dict to mimic browser requests
- **URL Handling**: Use `urljoin()` from `urllib.parse` for constructing full URLs from relative paths
- **Error Strategy**: Try multiple selector strategies in sequence (fallback pattern)
  ```python
  # Try Method 1: specific selector
  # If not found, try Method 2: alternative selector
  # If still not found, try Method 3: broader search with filtering
  ```
- **Politeness**: Add `time.sleep(1)` between requests to avoid overwhelming servers
- **File Validation**: Verify downloaded content (e.g., `response.content.startswith(b'%PDF')` for PDFs)
- **Idempotency**: Check if files exist before downloading (`filepath.exists()`)

## File Organization
- **Download Directories**: Create using `Path().mkdir(exist_ok=True)`
- **Filename Generation**: Extract from URL, fall back to date/timestamp pattern
- **Path Handling**: Use `pathlib.Path` exclusively (not `os.path`)

## Development Workflow
- **Run Scripts**: `python script_name.py` (VS Code terminal auto-uses venv)
- **Testing Changes**: Run the script directly - no test framework currently used
- **Debugging**: Print statements with visual separators (`"=" * 60`) for clarity

## Code Style
- Functions have descriptive docstrings with Returns section
- Print statements provide progress feedback at each major step
- Success indicators use checkmarks: `print(f"✓ Successfully...")`
- Configuration at top of file (BASE_URL, DOWNLOAD_DIR, etc.) for easy modification

## Common Patterns to Follow
- **Try-except blocks**: Wrap network calls with specific error messages
- **List comprehension**: Filter results inline (e.g., `[a for a in articles if 'keyword' in a['href']]`)
- **f-strings**: Use for all string formatting
- **Type hints**: Not currently used - feel free to add or omit
