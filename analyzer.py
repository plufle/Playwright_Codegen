import json
import requests
from pathlib import Path

recorded_script = Path(
    "recorded_script.py"
).read_text(encoding="utf-8")

framework_context = Path(
    "CONTEXT.md"
).read_text(encoding="utf-8")

prompt = f"""
You are a Senior QA Automation Architect.

You are NOT generating code.

You are analyzing a Playwright recording and determining
what framework components should be created.

Framework Information:

{framework_context}

Playwright Recording:

{recorded_script}

IMPORTANT RULES:

1. Think in terms of business actions.
2. DO NOT output Playwright actions.

BAD:
- click
- goto
- fill
- expect_visible

GOOD:
- login
- create_product
- upload_image
- convert_image
- download_pdf

3. DO NOT output BasePage methods.

BAD:
- click()
- goto()
- locator()

GOOD:
- upload_image()
- convert_to_pdf()
- download_pdf()

4. Determine:
   - Features
   - Page Objects
   - Tests
   - Test Data
   - Assertions
   - Workflow

5. Return VALID JSON ONLY.

Schema:

{{
  "feature_name": "",
  "feature_description": "",

  "workflow": [
    ""
  ],

  "required_components": [
    {{
      "type": "page|test|test_data",
      "name": "",
      "purpose": ""
    }}
  ],

  "page_objects": [
    {{
      "name": "",
      "responsibilities": []
    }}
  ],

  "tests": [
    {{
      "name": "",
      "type": "ui|api",
      "objective": ""
    }}
  ],

  "test_data": [
    {{
      "name": "",
      "description": ""
    }}
  ],

  "assertions": [
    {{
      "name": "",
      "description": ""
    }}
  ],

  "improvements": [
    ""
  ]
}}

Return ONLY JSON.
"""

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "qwen3-coder",
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0.1,
            "num_predict": 4000
        }
    }
)

analysis = response.json()["response"]

Path(
    "analysis.json"
).write_text(
    analysis,
    encoding="utf-8"
)

print("analysis.json generated")