
import json
from pathlib import Path

import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "config" / "tools.json"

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

def save_tool_config(config):
    """Save external tool configuration to JSON."""

    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(CONFIG_PATH, "w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)

    return True
def add_configured_tool(name, path):
    """Add or update an external tool configuration."""

    config = load_tool_config()
    tools = config.get("tools", [])

    updated = False

    for tool in tools:
        if tool.get("name") == name:
            tool["path"] = path
            updated = True
            break

    if not updated:
        tools.append({
            "name": name,
            "path": path
        })

    config["tools"] = tools

    return save_tool_config(config)