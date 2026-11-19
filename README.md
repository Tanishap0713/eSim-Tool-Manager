# eSim External Tool Manager

## Project Overview

The eSim External Tool Manager is a Python-based utility designed to manage external tools and dependencies required by the eSim electronic circuit simulation platform.

It helps users detect installed tools, check operating system compatibility, retrieve tool version information, view installation instructions, and manage tool configurations.

## Features

1. **Tool Detection:** Detects whether external tools such as NGSpice are installed.
2. **OS Compatibility:** Checks whether configured tools support the current operating system, including Windows and Linux.
3. **Version Management:** Retrieves version information for detected external tools.
4. **Installation Management:** Provides installation guidance for missing dependencies.
5. **Configuration Management:** Reads tool details and supported operating systems from a JSON configuration file.
6. **Automated Testing:** Uses pytest to verify important project functions.

## Technologies Used

- Python 3
- JSON
- Git
- Pytest
- Python standard libraries

## Project Structure

```text
eSim-Tool-Manager/
│
├── config/
│   └── tools.json
│
├── src/
│   ├── main.py
│   ├── tool_manager.py
│   └── config_manager.py
│
├── tests/
│   └── test_tool_manager.py
│
├── docs/
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3.10 or later
- pip
- Git
- pytest

## Installation and Setup

1. Clone or download the project.
2. Open the project directory in the terminal.
3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux:**

```bash
source venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Execute the main program:

```bash
python src/main.py
```

The program displays system information, tool detection results, OS compatibility, version information, installation instructions, and configured tool details.

## Running Automated Tests

Execute:

```bash
python -m pytest -v
```

The project currently includes five automated tests covering system information, tool detection, OS compatibility, version management, and installation management.

## Configuration

External tool information is maintained in:

```text
config/tools.json
```

The configuration includes:

- Tool name
- Executable command
- Description
- Supported operating systems
- Whether the tool is required

## Current Tool Support

| Tool | Purpose |
|---|---|
| NGSpice | Electronic circuit simulation |

## Project Status

The initial implementation includes tool detection, OS compatibility checking, version information retrieval, installation guidance, JSON-based configuration management, and automated tests.

## Future Improvements

- Support additional external tools.
- Implement automated tool installation.
- Add tool update and upgrade functionality.
- Improve error handling and logging.
- Expand automated test coverage.

## Author

Developed as part of the FOSSEE eSim Winter Internship 2026 project.

