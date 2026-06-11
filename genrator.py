import json
import requests
from pathlib import Path

# ==========================================
# LOAD INPUTS
# ==========================================

analysis_json = Path(
    "analysis.json"
).read_text(
    encoding="utf-8"
)

recorded_script = Path(
    "recorded_script.py"
).read_text(
    encoding="utf-8"
)

# ==========================================
# PROMPT
# ==========================================

prompt = f"""
You are a Senior QA Automation Architect and Playwright Expert.

You are generating a COMPLETE automation project from:

1. analysis.json
2. Playwright recorded_script.py

==================================================
ANALYSIS
========

{analysis_json}

==================================================
PLAYWRIGHT RECORDING
====================

{recorded_script}

==================================================
PRIMARY OBJECTIVE
=================

Generate a COMPLETE, RUNNABLE Playwright + Pytest automation project.

The generated project must execute successfully after:

pip install -r requirements.txt
playwright install
pytest

Do not generate code that requires manual modification.

==================================================
PROJECT RULES
=============

1. Use Python.
2. Use Pytest.
3. Use Playwright.
4. Follow Page Object Model (POM).
5. Page classes contain:

   * locators
   * actions
   * helper methods
6. Page classes MUST NOT contain assertions.
7. Tests contain all assertions.
8. Extract useful information from the Playwright recording.
9. Convert raw Playwright actions into reusable business methods.
10. Remove unnecessary actions.
11. Improve maintainability.
12. Generate runnable code.
13. Do not generate TODO comments.
14. Do not generate placeholder methods.
15. Create only required files.
16. Use Allure reporting.
17. Add meaningful Allure annotations.
18. Use:

    * @allure.feature()
    * @allure.story()
    * @allure.title()
19. Use allure.step() for major business actions.
20. Generate production-quality code.
21. All generated imports must resolve successfully.
22. Every generated file must be complete and executable.

==================================================
PYTHON PACKAGE RULES
====================

Generate:

pages/**init**.py
tests/**init**.py
test_data/**init**.py

Generate:

conftest.py

Purpose:

* Prevent ModuleNotFoundError issues
* Ensure imports work correctly
* Make generated folders valid Python packages

==================================================
DEPENDENCY RULES
================

If Playwright pytest fixtures are used:

page
browser
context

requirements.txt MUST contain:

pytest
playwright
pytest-playwright
allure-pytest

Do not omit pytest-playwright.

==================================================
PAGE OBJECT RULES
=================

BAD:

page.click(...)
page.fill(...)
page.goto(...)

GOOD:

login()
upload_image()
convert_to_pdf()
download_pdf()

Page Objects should represent business actions.

Do not expose Playwright implementation details to tests.

==================================================
ASSERTION RULES
===============

Tests contain all assertions.

Page Objects MUST NOT contain:

* assert statements
* expect() assertions
* pytest assertions

Generate meaningful validations.

Examples:

assert download is not None

assert filename.endswith(".pdf")

assert success_message.is_visible()

Do not simply copy recorded assertions.

==================================================
TEST DATA RULES
===============

Move reusable constants into test_data.

Examples:

BASE_URL
EXPECTED_HEADING
EXPECTED_SUCCESS_MESSAGE
TEST_IMAGE

Do not hardcode reusable values throughout the project.

==================================================
DOWNLOAD RULES
==============

Generated download URLs from recordings are temporary.

Use a Generic URL to validate

3. Validate:

   * download exists
   * filename
   * extension


==================================================
ALLURE RULES
============

Every generated test must include:

import allure

Example:

@allure.feature("File Conversion")
@allure.story("JPG to PDF")
@allure.title("Verify JPG image can be converted to PDF")

Use allure.step() around major actions.

Example:

with allure.step("Upload JPG image"):
page.upload_image(...)

with allure.step("Convert image to PDF"):
page.convert_to_pdf()

with allure.step("Verify conversion success"):
assert ...

==================================================
TARGET PROJECT STRUCTURE
========================

generated_project/

├── pages/
│   ├── **init**.py
│   └── <page_objects>.py
│
├── tests/
│   ├── **init**.py
│   └── <test_files>.py
│
├── test_data/
│   ├── **init**.py
│   └── <data_files>.py
│
├── conftest.py
├── requirements.txt
├── pytest.ini
└── README.md

==================================================
RECORDING INTERPRETATION RULES
==============================

The Playwright recording is only a source of information.

DO NOT blindly copy recorded code.

Instead:

1. Identify user intent.
2. Identify business actions.
3. Generate maintainable architecture.
4. Improve poor patterns found in recordings.

The generated project should represent the user's workflow, not the raw recording.

==================================================
OUTPUT FORMAT
=============

Return ONLY valid JSON.

Schema:

{{
"project_name": "",
"folders": [
"pages",
"tests",
"test_data"
],
"dependencies": [
"pytest",
"playwright",
"pytest-playwright",
"allure-pytest"
],
"files": [
{{
"path": "",
"content": ""
}}
]
}}

Rules:

* path is relative to generated_project
* include ALL files needed
* content must contain FULL file content
* generate every required package file
* generate complete runnable code
* no markdown
* no explanations
* no text outside JSON

Return JSON only.

"""

# ==========================================
# CALL OLLAMA
# ==========================================

print("Generating project...")

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "qwen3-coder",
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0.05,
            "top_p": 0.9,
            "num_predict": 16000
        }
    },
    timeout=600
)

response.raise_for_status()

generated = response.json()["response"]

# ==========================================
# SAVE RAW RESPONSE
# ==========================================

Path(
    "llm_output.json"
).write_text(
    generated,
    encoding="utf-8"
)

# ==========================================
# PARSE JSON
# ==========================================

try:
    result = json.loads(generated)

except Exception as e:
    print("Failed to parse model response")
    print(e)

    print("\nSaved raw response to:")
    print("llm_output.json")

    raise

# ==========================================
# CREATE PROJECT ROOT
# ==========================================

project_root = Path("generated_project")

project_root.mkdir(
    exist_ok=True
)

# ==========================================
# CREATE FOLDERS
# ==========================================

for folder in result.get("folders", []):

    folder_path = (
        project_root
        / folder
    )

    folder_path.mkdir(
        parents=True,
        exist_ok=True
    )

    print(f"Created folder: {folder}")

# ==========================================
# CREATE FILES
# ==========================================

for file in result.get("files", []):

    file_path = (
        project_root
        / file["path"]
    )

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    file_path.write_text(
        file["content"],
        encoding="utf-8"
    )

    print(f"Created file: {file['path']}")

# ==========================================
# SUMMARY
# ==========================================

print("\n================================")
print("PROJECT GENERATED SUCCESSFULLY")
print("================================")

print(f"Project Name: {result.get('project_name')}")

print("\nLocation:")
print(project_root.resolve())