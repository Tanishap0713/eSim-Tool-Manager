# eSim External Tool Manager
## Execution Instructions

### 1. Prerequisites

Before running the project, ensure that the following are installed:

- Python 3
- pip (Python package manager)
- Git (optional, for cloning the repository)
- NGSpice (required for testing NGSpice detection)
- Visual Studio Code or another Python-supported terminal

### 2. Download or Clone the Project

Clone the GitHub repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd eSim-Tool-Manager
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### 3. Create a Virtual Environment

Run:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Required Packages

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the testing framework:

```bash
python -m pip install pytest
```

If additional dependencies are listed in requirements.txt, install them using:

```bash
python -m pip install -r requirements.txt
```

### 5. Configure NGSpice

Install NGSpice on the system if it is not already installed.

Ensure that the NGSpice executable is accessible through the system PATH or the supported configuration/environment variable.

The application checks for the NGSpice executable and retrieves its installation path and version.

### 6. Run the Application

From the project root directory, execute:

```bash
python src/main.py
```

The application displays:

- System information
- External tool detection
- Operating system compatibility
- Tool version information
- Installation instructions when a tool is missing
- Configuration management results

### 7. Run Automated Tests

Execute the following command from the project root directory:

```bash
python -m pytest -v
```

The tests verify important tool manager functions.

### 8. Expected Results

When NGSpice is installed and detected correctly, the application should display:

- NGSpice installation status
- NGSpice executable path
- Detected version information
- Operating system compatibility
- Saved tool configuration

The automated test suite should complete successfully.

### 9. Troubleshooting

**Problem: Python is not recognized**

Check that Python is installed and added to the system PATH.

**Problem: pytest module not found**

Run:

```bash
python -m pip install pytest
```

**Problem: NGSpice not detected**

Check the NGSpice installation directory and executable path. Ensure the executable is accessible to the application.

**Problem: Configuration not found**

Verify that the configuration directory and tools.json file exist.

### 10. Project Directory Structure

```text
eSim-Tool-Manager/
├── config/
│   └── tools.json
├── src/
│   ├── main.py
│   ├── tool_manager.py
│   └── config_manager.py
├── tests/
│   └── test_tool_manager.py
├── docs/
│   ├── design_document.md
│   └── execution_instructions.md
├── README.md
├── requirements.txt
└── .gitignore
```

### 11. Conclusion

The eSim External Tool Manager can be executed through a Python terminal. Its modular structure makes it easier to detect dependencies, retrieve tool information, manage configurations and run automated tests.