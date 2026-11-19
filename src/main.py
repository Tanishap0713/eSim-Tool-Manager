
from config_manager import get_configured_tools
from tool_manager import (
    get_system_info,
    detect_tools,
    check_os_compatibility,
    get_tool_versions,
    get_installation_instructions
)
def main():
    print("=" * 50)
    print("          eSim TOOL MANAGER")
    print("=" * 50)

    print("\nSYSTEM INFORMATION")
    print("-" * 50)

    system = get_system_info()

    for key, value in system.items():
        print(f"{key}: {value}")

    print("\nEXTERNAL TOOL DETECTION")
    print("-" * 50)

    tools = detect_tools()

    for tool in tools:
        print("Tool:", tool["name"])
        print("Installed:", tool["installed"])
        print("Location:", tool["path"])
        print("Version:", tool["version"])
        print("-" * 30)


if __name__ == "__main__":
    print("\nOS COMPATIBILITY CHECK")
    print("-" * 50)

    compatibility_results = check_os_compatibility()

    for result in compatibility_results:
        print("Tool:", result["name"])
        print("Current OS:", result["current_os"])
        print("Supported OS:", result["supported_os"])
        print("Compatible:", result["compatible"])
        print("-" * 30)
    print("\nTOOL VERSION MANAGEMENT")
    print("-" * 50)

    versions = get_tool_versions()

    for tool in versions:
        print("Tool:", tool["name"])
        print("Installed:", tool["installed"])
        print("Version:", tool["version"])
        print("-" * 30)
    print("\nINSTALLATION MANAGEMENT")
    print("-" * 50)

    installation_results = get_installation_instructions()

    if installation_results:
        for tool in installation_results:
            print("Tool:", tool["name"])
            print("Status:", tool["status"])
            print("Instructions:", tool["instructions"])
            print("-" * 30)
    else:
        print("All configured tools are installed.")
print("\n--- Configuration Management ---")

configured_tools = get_configured_tools()

for tool in configured_tools:
    print("Tool:", tool["name"])
    print("Command:", tool["command"])
    print("Supported OS:", tool["supported_os"])
    print("Required:", tool["required"])