
import platform
import shutil
import subprocess


def get_system_info():
    """Get operating system information."""

    return {
        "operating_system": platform.system(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "python_version": platform.python_version()
    }


def check_tool(tool_name, command):
    """Check whether an external tool is installed."""

    tool_path = shutil.which(command)

    if tool_path is None:
        return {
            "name": tool_name,
            "installed": False,
            "path": None,
            "version": "Not installed"
        }

    try:
        result = subprocess.run(
            [command, "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )

        version = result.stdout.strip() or result.stderr.strip()

        if not version:
            version = "Version information unavailable"

    except Exception as error:
        version = str(error)

    return {
        "name": tool_name,
        "installed": True,
        "path": tool_path,
        "version": version.splitlines()[0]
    }


def detect_tools():
    """Detect external simulation tools."""

    tools = [
        ("NGSpice", "ngspice")
    ]

    results = []

    for name, command in tools:
        results.append(check_tool(name, command))

    return results



def check_os_compatibility():
    """Check operating system compatibility."""

    try:
        from .config_manager import get_configured_tools
    except ImportError:
        from config_manager import get_configured_tools

    current_os = platform.system()
    configured_tools = get_configured_tools()

    results = []

    for tool in configured_tools:
        supported_os = tool.get("supported_os", [])

        results.append({
            "name": tool["name"],
            "current_os": current_os,
            "supported_os": supported_os,
            "compatible": current_os in supported_os
        })

    return results



def get_tool_versions():
    """Get version information for detected tools."""

    tools = detect_tools()
    versions = []

    for tool in tools:
        versions.append({
            "name": tool["name"],
            "installed": tool["installed"],
            "version": tool["version"]
        })

    return versions


def get_installation_instructions():
    """Provide installation instructions for missing tools."""

    tools = detect_tools()
    current_os = platform.system()
    instructions = []

    for tool in tools:

        if not tool["installed"]:

            if current_os == "Windows":
                message = (
                    "Download NGSpice from "
                    "https://ngspice.sourceforge.io/download.html. "
                    "Follow the Windows installation instructions."
                )

            elif current_os == "Linux":
                message = (
                    "Run: sudo apt update && "
                    "sudo apt install ngspice"
                )

            else:
                message = "Visit the official NGSpice download page."

            instructions.append({
                "name": tool["name"],
                "status": "Not installed",
                "instructions": message
            })

    return instructions
