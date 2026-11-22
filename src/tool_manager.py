import os
import platform
import shutil
import subprocess

# Known NGSpice install locations (Windows). Can be overridden with the
# NGSPICE_PATH environment variable.
NGSPICE_PATHS = [
    r"D:\ngspice-47_64\Spice64\bin\ngspice_con.exe",
    r"D:\ngspice-47_64\Spice64\bin\ngspice.exe",
]


def get_system_info():
    """Get operating system information."""
    return {
        "operating_system": platform.system(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "python_version": platform.python_version(),
    }


def detect_ngspice():
    """Return the path to the NGSpice executable, or None if not found."""

    # 1. Environment variable override
    env_path = os.environ.get("NGSPICE_PATH")
    if env_path and os.path.isfile(env_path):
        return env_path

    # 2. Known install locations
    for path in NGSPICE_PATHS:
        if os.path.isfile(path):
            return path

    # 3. Anything on the system PATH
    for command in ("ngspice_con.exe", "ngspice.exe", "ngspice"):
        found = shutil.which(command)
        if found:
            return found

    return None


def check_tool(tool_name, tool_path):
    """Check an external tool, given the path to its executable (or None)."""

    if tool_path is None:
        return {
            "name": tool_name,
            "installed": False,
            "path": None,
            "version": "Not installed",
        }

    try:
        result = subprocess.run(
            [tool_path, "--version"],
            capture_output=True,
            text=True,
            timeout=10,
            stdin=subprocess.DEVNULL,  # prevents NGSpice waiting for input
        )
        output = (result.stdout or result.stderr).strip()
        version = output.splitlines()[0] if output else "Version information unavailable"

    except Exception as error:
        version = f"Found, but version check failed: {error}"

    return {
        "name": tool_name,
        "installed": True,
        "path": tool_path,
        "version": version,
    }


def detect_tools():
    """Detect external simulation tools."""

    detected_tools = []

    ngspice_path = detect_ngspice()

    if ngspice_path:
        tool_info = {
            "name": "ngspice",
            "installed": True,
            "path": ngspice_path,
            "version": "Unknown"
        }

        try:
            process = subprocess.run(
                [ngspice_path, "-v"],
                capture_output=True,
                text=True,
                timeout=10
            )

            version_output = (
                (process.stdout or "") +
                (process.stderr or "")
            )

            for line in version_output.splitlines():
                if "ngspice-" in line.lower():
                    tool_info["version"] = line.strip()
                    break

            if tool_info["version"] == "Unknown" and version_output.strip():
                tool_info["version"] = version_output.strip().splitlines()[0]

        except Exception as error:
            tool_info["version"] = f"Version check failed: {error}"

        detected_tools.append(tool_info)

    else:
        detected_tools.append({
            "name": "ngspice",
            "installed": False,
            "path": None,
            "version": "Not installed"
        })

    return detected_tools


def check_os_compatibility():
    """Check OS compatibility for detected tools."""

    current_os = platform.system()
    compatibility = []

    supported_os = ["Windows", "Linux", "Darwin"]

    for tool in detect_tools():
        compatibility.append({
            "name": tool["name"],
            "compatible": current_os in supported_os,
            "operating_system": current_os
        })

    return compatibility


def get_tool_versions():
    """Get version information for detected tools."""

    return [
        {
            "name": tool["name"],
            "installed": tool["installed"],
            "version": tool["version"],
        }
        for tool in detect_tools()
    ]


def get_installation_instructions():
    """Provide installation instructions for missing tools."""

    current_os = platform.system()
    instructions = []

    for tool in detect_tools():
        if tool["installed"]:
            continue

        if current_os == "Windows":
            message = (
                "Download NGSpice from "
                "https://ngspice.sourceforge.io/download.html "
                "and follow the Windows installation instructions."
            )
        elif current_os == "Linux":
            message = "Run: sudo apt update && sudo apt install ngspice"
        elif current_os == "Darwin":
            message = "Run: brew install ngspice"
        else:
            message = "Visit https://ngspice.sourceforge.io/download.html"

        instructions.append({
            "name": tool["name"],
            "status": "Not installed",
            "instructions": message,
        })

    return instructions


if __name__ == "__main__":
    info = get_system_info()
    print("=== System Information ===")
    for key, value in info.items():
        print(f"{key}: {value}")

    print("\n=== Tool Detection ===")
    for tool in detect_tools():
        print(f"Tool      : {tool['name']}")
        print(f"Installed : {tool['installed']}")
        print(f"Path      : {tool['path']}")
        print(f"Version   : {tool['version']}")

    print("\n=== OS Compatibility ===")
    for item in check_os_compatibility():
        print(f"{item['name']}: compatible = {item['compatible']}")

    missing = get_installation_instructions()
    if missing:
        print("\n=== Installation Instructions ===")
        for item in missing:
            print(f"{item['name']}: {item['instructions']}")