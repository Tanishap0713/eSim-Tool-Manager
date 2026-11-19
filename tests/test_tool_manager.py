
from src.tool_manager import (
    get_system_info,
    detect_tools,
    check_os_compatibility,
    get_tool_versions,
    get_installation_instructions
)


def test_get_system_info():
    info = get_system_info()

    assert "operating_system" in info
    assert "python_version" in info
    assert "architecture" in info


def test_detect_tools():
    tools = detect_tools()

    assert isinstance(tools, list)
    assert len(tools) > 0
    assert "name" in tools[0]
    assert "installed" in tools[0]


def test_check_os_compatibility():
    results = check_os_compatibility()

    assert isinstance(results, list)
    assert len(results) > 0
    assert "compatible" in results[0]


def test_get_tool_versions():
    versions = get_tool_versions()

    assert isinstance(versions, list)
    assert "version" in versions[0]


def test_installation_management():
    instructions = get_installation_instructions()

    assert isinstance(instructions, list)
