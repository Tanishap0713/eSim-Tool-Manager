
import json
from pathlib import Path


def load_tool_config():
    """Load external tool configuration from JSON."""

    project_root = Path(__file__).resolve().parent.parent
    config_path = project_root / "config" / "tools.json"

    try:
        with open(config_path, "r", encoding="utf-8") as file:
            config = json.load(file)

        return config

    except FileNotFoundError:
        print("Error: tools.json file not found.")
        return {"tools": []}

    except json.JSONDecodeError:
        print("Error: Invalid JSON configuration.")
        return {"tools": []}


def get_configured_tools():
    """Return the list of configured tools."""

    config = load_tool_config()
    return config.get("tools", [])
