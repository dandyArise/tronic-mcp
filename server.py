import asyncio
from fastmcp import FastMCP
from loguru import logger
from config.settings import get_settings
from tools.tts_tools import register_tools

settings = get_settings()

def create_server() -> FastMCP:
    mcp = FastMCP(settings.mcp_server_name)
    
    # Register all tools
    register_tools(mcp)
    
    return mcp

if __name__ == "__main__":
    logger.info(f"Starting {settings.mcp_server_name}...")
    mcp_server = create_server()
    # Run the server (defaults to stdio for MCP)
    mcp_server.run()
