"""
Demo C: Agent Learns a Skill

Simulates the skill creation loop:
1. Agent completes a complex task (python project setup)
2. Agent autonomously creates a skill to capture the workflow
3. Next request: agent loads its own skill and completes in 2 steps

Run this to generate the demo prompts and expected skill content.
"""

# The task prompt that triggers skill creation
TASK_PROMPT = """
Set up a new Python project at /workspace/myproject with:
- pyproject.toml configured for Python 3.11+
- pytest, black, ruff as dev dependencies  
- A src/myproject/__init__.py with a version string
- A tests/test_basic.py that imports and tests it
- A Makefile with: make test, make lint, make format targets
- A .github/workflows/ci.yml for GitHub Actions

Make sure `make test` actually passes before you're done.
"""

# What the agent writes to the skill after completing the task
SKILL_CONTENT = """---
name: python-project-setup
description: Set up a new Python project with pyproject.toml, pytest, black, ruff, Makefile, and GitHub Actions CI. Use when user asks to scaffold a new Python project.
version: 1.0.0
metadata:
  hermes:
    tags: [python, project-setup, devops]
    category: devops
    requires_toolsets: [terminal, file]
---

# Python Project Setup

## When to Use
User asks to create/scaffold/initialise a new Python project with testing and linting.

## Procedure

### 1. Create directory structure
```bash
mkdir -p {project_dir}/src/{package_name} {project_dir}/tests {project_dir}/.github/workflows
```

### 2. pyproject.toml
```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "{package_name}"
version = "0.1.0"
requires-python = ">=3.11"

[project.optional-dependencies]
dev = ["pytest>=8.0", "black>=24.0", "ruff>=0.3"]

[tool.ruff]
line-length = 88
[tool.black]
line-length = 88
```

### 3. src/{package_name}/__init__.py
```python
__version__ = "0.1.0"
```

### 4. tests/test_basic.py
```python
from {package_name} import __version__

def test_version():
    assert __version__ == "0.1.0"
```

### 5. Makefile
```makefile
.PHONY: test lint format

test:
\tpytest tests/ -v

lint:
\truff check src/ tests/

format:
\tblack src/ tests/
```

### 6. .github/workflows/ci.yml
```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {{ python-version: '3.11' }}
      - run: pip install -e ".[dev]"
      - run: make test
      - run: make lint
```

### 7. Install and verify
```bash
cd {project_dir}
pip install -e ".[dev]"
make test  # must pass before done
```

## Pitfalls
- Always run `make test` at the end — don't skip verification
- Use `src/` layout (not flat) — avoids import collision issues
- pyproject.toml `[build-system]` block required for `pip install -e`

## Verification
`make test` exits 0 and shows green pytest output.
"""

# The follow-up request that demonstrates skill reuse
FOLLOWUP_PROMPT = """
Set up another Python project at /workspace/datatools — same structure as before.
"""

# What the agent does differently with the skill loaded (2 steps not 12)
FOLLOWUP_WITH_SKILL = """
[Agent loads python-project-setup skill]
[Agent reads the procedure]
[Agent executes all steps as a single bash script]
Done. /workspace/datatools is set up with pyproject.toml, pytest, black, ruff, Makefile, and CI.
`make test` passes ✅

(2 tool calls vs 12 on the first run)
"""


def print_demo():
    print("=" * 60)
    print("DEMO C: Agent Learns a Skill")
    print("=" * 60)
    print("\n📋 STEP 1: Complex task sent to agent")
    print("-" * 40)
    print(TASK_PROMPT.strip())

    print("\n\n🤖 STEP 2: Agent completes task (12 tool calls)")
    print("-" * 40)
    print("terminal: mkdir -p /workspace/myproject/src/myproject ...")
    print("write_file: pyproject.toml")
    print("write_file: src/myproject/__init__.py")
    print("write_file: tests/test_basic.py")
    print("write_file: Makefile")
    print("write_file: .github/workflows/ci.yml")
    print("terminal: pip install -e '.[dev]'")
    print("terminal: make test  ← PASSES ✅")
    print("... 4 more tool calls for verification")

    print("\n\n📚 STEP 3: Agent writes skill autonomously")
    print("-" * 40)
    print("skill_manage(action='create', name='python-project-setup', content=...)")
    print("[Skill saved to ~/.hermes/skills/devops/python-project-setup/SKILL.md]")

    print("\n\n💬 STEP 4: Follow-up request the next day")
    print("-" * 40)
    print(FOLLOWUP_PROMPT.strip())

    print("\n\n⚡ STEP 5: Agent uses its own skill (2 tool calls)")
    print("-" * 40)
    print(FOLLOWUP_WITH_SKILL.strip())

    print("\n\n📄 The skill that was created:")
    print("-" * 40)
    print(SKILL_CONTENT.strip())


if __name__ == "__main__":
    print_demo()
