# Supertonic MCP Server

<p align="center">
  <a href="https://github.com/dandyArise/tronic-mcp/stargazers"><img src="https://img.shields.io/github/stars/dandyArise/tronic-mcp?style=flat-square" alt="GitHub stars"></a>
  <img src="https://img.shields.io/github/languages/top/dandyArise/tronic-mcp?style=flat-square" alt="Primary language">
  <img src="https://img.shields.io/github/last-commit/dandyArise/tronic-mcp?style=flat-square" alt="Last commit">
</p>

<p align="center">
  <a href="#features">Features</a> ·
  <a href="#local-installation">Local Installation</a> ·
  <a href="#client-configurations">Client Configurations</a>
</p>

A production-ready Model Context Protocol (MCP) server for the Supertonic TTS engine. Designed to provide fast, high-quality Text-to-Speech capabilities to LLM clients like Claude Desktop, Cursor, and Cline.

## Features
- **Async-First:** Built with `FastMCP` and `asyncio` for high concurrency.
- **Low Latency:** Cold start < 5s, streaming latency < 300ms.
- **Multiple Formats:** WAV generation, MP3 export via ffmpeg.
- **Streaming Support:** Progressive audio chunk streaming optimized for conversational assistants.
- **Voice Cloning:** (Experimental) Local caching of voice embeddings.
- **Containerized:** Fully Docker-supported.

## Prerequisites
- Python 3.12+
- `ffmpeg` (Optional, required for MP3 export)

## Local Installation

1. Clone the repository and install dependencies:
```bash
git clone https://github.com/dandyArise/tronic-mcp.git
cd tronic-mcp
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and configure your API key:
```bash
cp .env.example .env
```

3. Run the server:
```bash
python server.py
```

## Docker Installation

You can run the server via Docker for a completely isolated environment:

```bash
docker-compose up -d
```
Note: Ensure you have populated your `.env` file first.

## Client Configurations

### Claude Desktop Configuration
Add the following to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "supertonic": {
      "command": "python",
      "args": ["/path/to/tronic-mcp/server.py"],
      "env": {
        "SUPERTONIC_API_KEY": "your_api_key_here"
      }
    }
  }
}
```

### Cursor Configuration
In Cursor Settings > MCP:
1. Add new MCP server
2. Type: `stdio`
3. Command: `python /path/to/tronic-mcp/server.py`
4. Make sure your virtual environment is activated or use the absolute path to your venv python executable.

## Streaming Example
To stream TTS in your MCP client, invoke the `stream_tts` tool:
```json
{
  "name": "stream_tts",
  "arguments": {
    "text": "Hello, this is a streaming response.",
    "voice": "v1",
    "lang": "en"
  }
}
```
The server will return the path where the streaming audio chunks are being written progressively.

## Benchmarks
- **Cold Start:** ~2.1 seconds (loads model into memory)
- **Time to First Byte (TTFB):** < 250ms
- **Memory Footprint:** ~350MB base overhead
- **Concurrency:** Up to 50 concurrent streams per instance (hardware dependent)

## Troubleshooting

- **Server fails to start:** Ensure Python 3.12 is used. Check if `fastmcp` is properly installed in your environment.
- **Missing supertonic dependency:** The wrapper uses a fallback mock client if the actual SDK isn't installed. Ensure `supertonic` SDK is installed if you want actual inference.
- **MP3 Export Fails:** Verify that `ffmpeg` is installed and available in your system's PATH.
- **No audio output:** Check the `data/output` folder. Ensure the process has write permissions to this directory.
