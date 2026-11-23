# eSim External Tool Manager
## Design Document – FOSSEE Winter Internship 2026

### 1. Project Overview

The eSim External Tool Manager is a Python-based utility designed to detect, check and manage external tools and dependencies required by the eSim electronic circuit simulation platform.

External tools such as NGSpice are essential for circuit simulation. Manually checking their installation, executable paths, versions and configurations can be difficult for users.

This project aims to simplify these tasks through an automated tool management utility.

### 2. Project Objectives

- Automatically detect required external tools.
- Check whether dependencies are installed.
- Verify operating system compatibility.
- Retrieve installed tool version information.
- Provide installation instructions when a required tool is missing.
- Save and retrieve tool configuration details.
- Provide a simple command-line interface for users.

### 3. Functional Requirements

The project addresses the following requirements:

1. **Dependency Checker:** Detects whether NGSpice is installed and retrieves its executable path.
2. **Configuration Handling:** Saves and retrieves tool configuration details using a JSON configuration file.
3. **Tool Installation Management:** Provides installation guidance when a required tool is unavailable.
4. **Version Management:** Retrieves and displays the installed tool version.
5. **Operating System Compatibility:** Checks whether the current operating system is supported.
6. **User Interface:** Provides a command-line interface to display tool information and results.

### 4. System Architecture

The project follows a modular architecture consisting of the following components:

**A. main.py**
- Acts as the main entry point.
- Displays system information.
- Calls the tool detection and compatibility functions.
- Displays version information and installation instructions.
- Handles configuration operations.

**B. tool_manager.py**
- Detects external tools.
- Locates the NGSpice executable.
- Checks operating system compatibility.
- Retrieves tool version information.
- Provides installation instructions.

**C. config_manager.py**
- Loads configuration data.
- Saves configuration information.
- Retrieves configured tools.
- Updates tool configuration.

**D. tools.json**
- Stores tool configuration information in JSON format.

**E. test_tool_manager.py**
- Contains automated tests for the tool manager.
- Verifies important functions using pytest.

### 5. Technologies Used

- Programming Language: Python
- Configuration Format: JSON
- Testing Framework: pytest
- Development Environment: Visual Studio Code
- External Simulation Tool: NGSpice 47
- Version Control: Git and GitHub

### 6. Working Methodology

The application follows this workflow:

1. The user launches the program.
2. The system information is collected.
3. The tool manager checks for installed external tools.
4. NGSpice is detected and its executable path is retrieved.
5. The installed version is checked.
6. Operating system compatibility is evaluated.
7. Installation instructions are provided if the tool is missing.
8. Tool configuration is saved in the JSON file.
9. The configured tools are retrieved and displayed.
10. The user receives the results through the command-line interface.

## 7. Configuration File Format

The project uses a JSON configuration file to store NGSpice tool details.

The configuration file is located at:

`config/tools.json`

It stores the following information:

- Tool name.
- Installed NGSpice version.
- Executable file path.
- Supported operating system.
- NGSpice console executable path.

The configuration file currently contains the following structure:

```json
{
    "ngspice": {
        "name": "NGSpice",
        "version": "47",
        "path": "D:\\ngspice-47_64\\Spice64\\bin\\ngspice.exe",
        "os": [
            "Windows"
        ]
    },
    "tools": [
        {
            "name": "ngspice",
            "path": "D:\\ngspice-47_64\\Spice64\\bin\\ngspice_con.exe"
        }
    ]
}
```

JSON makes the configuration easy to read, store and extend for additional external tools.

**Note:** The executable paths shown above are specific to the development computer and may need to be changed on another system.

### 8. Testing and Validation

The project has been tested using pytest.

The following areas were covered:

- System information retrieval.
- External tool detection.
- Operating system compatibility.
- Version management.
- Installation management.

**Test Result:** All 5 automated tests passed successfully.

The application was also executed through the VS Code terminal to verify NGSpice detection, version retrieval and configuration handling.

### 9. Current Implementation and Scope

The current implementation successfully detects NGSpice version 47, checks operating system compatibility, retrieves tool information and manages configuration data.

Installation management currently provides guidance rather than automatically installing software.

Automatic updates, upgrades and a graphical user interface are outside the current implementation scope and may be considered for future development.

### 10. Future Enhancements

- Automatic installation of external dependencies.
- Automatic update and upgrade functionality.
- Support for additional simulation tools.
- Graphical user interface.
- Advanced dependency and compatibility checks.
- Improved error handling and logging.

### 11. Conclusion

The eSim External Tool Manager provides a modular approach to managing external simulation dependencies.

It reduces manual effort by automating tool detection, version checking, compatibility checking and configuration handling.

The project demonstrates the use of Python, modular programming, JSON configuration management and automated testing to support the eSim environment.

---

**Project:** eSim External Tool Manager  
**Internship:** FOSSEE Winter Internship 2026  
**Task:** Task 5 – Tool Manager