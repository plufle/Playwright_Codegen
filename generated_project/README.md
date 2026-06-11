# Image to PDF Conversion Automation

This project automates the JPG to PDF conversion workflow using Playwright and Pytest.

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Install Playwright browsers:
   ```bash
   playwright install
   ```

3. Run tests:
   ```bash
   pytest
   ```

## Project Structure

- `pages/` - Page Object Models
- `tests/` - Test files
- `test_data/` - Test data constants
- `conftest.py` - Pytest fixtures
- `requirements.txt` - Dependencies
- `pytest.ini` - Pytest configuration