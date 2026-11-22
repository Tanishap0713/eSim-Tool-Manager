
from config_manager import (get_configured_tools, add_configured_tool)

from tool_manager import (
    get_system_info,
    detect_tools,
    check_os_compatibility,
    get_tool_versions,
    get_installation_instructions,
    detect_ngspice
)


def main():

    print("\n===================================")
    print("       eSim TOOL MANAGER")
    print("===================================\n")

    # 1. System Information
    print("1. SYSTEM INFORMATION")
    system_info = get_system_info()
    print(system_info)

    # 2. OS Compatibility
    print("\n2. OS COMPATIBILITY CHECK")
    compatibility = check_os_compatibility()
    print("Compatibility:", compatibility)

    # 3. NGSpice Detection
    print("\n3. NGSPICE DETECTION")

    ngspice_path = detect_ngspice()

    if ngspice_path:
        print("NGSpice Installed: True")
        print("NGSpice Path:", ngspice_path)
    else:
        print("NGSpice Installed: False")
        print("NGSpice Path: Not Found")

    # 4. Tool Detection
    print("\n4. TOOL DETECTION")
    detected_tools = detect_tools()
    print(detected_tools)

    # 5. Tool Version Management
    print("5. Tool Version Management")
    try:
        versions = get_tool_versions()
        print("Tool Versions:", versions)

    except Exception as error:
      print("Version check error:", error)

    # 6. Installation Management
    print("6. INSTALLATION MANAGEMENT")

    try:
        instructions = get_installation_instructions()
        print("Installation Instructions:", instructions)

    except Exception as error:
        print("Installation instruction error:", error)

    # 7. Configuration Management
    print("\n7. CONFIGURATION MANAGEMENT")

    try:
        ngspice_path = detect_ngspice()

        if ngspice_path:
            add_configured_tool("ngspice", ngspice_path)
            print("NGSpice configuration saved successfully.")
        else:
            print("NGSpice path not found.")

        configured_tools = get_configured_tools()

        print("Configured Tools:")

        for tool in configured_tools:
            print("-", tool)

    except Exception as error:
        print("Configuration error:", error)

print("\n===================================")
print("       TOOL MANAGER FINISHED")
print("===================================")



if __name__ == "__main__":
    main()