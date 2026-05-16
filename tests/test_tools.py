import pytest
from fastmcp import FastMCP
from server import create_server

def test_server_creation():
    mcp = create_server()
    assert isinstance(mcp, FastMCP)
    assert mcp.name == "supertonic-mcp"
