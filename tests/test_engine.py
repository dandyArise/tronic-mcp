import pytest
from services.tts_engine import TTSEngine

@pytest.mark.asyncio
async def test_engine_initialization():
    engine = TTSEngine()
    assert engine.is_ready == True

@pytest.mark.asyncio
async def test_list_voices():
    engine = TTSEngine()
    voices = await engine.list_voices()
    assert len(voices) > 0
    assert voices[0].id == "v1"
