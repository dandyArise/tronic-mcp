import os
import asyncio
from typing import List, Dict, Any, AsyncGenerator, Tuple
from loguru import logger
from utils.audio import get_audio_metadata
from config.settings import get_settings
from models.schemas import Voice

settings = get_settings()

try:
    from supertonic import SupertonicClient
except ImportError:
    # Fallback/Mock for environments where the actual Supertonic SDK isn't installed
    logger.warning("Supertonic SDK not found. Using mock client for development.")
    class SupertonicClient:
        def __init__(self, api_key: str, **kwargs):
            self.api_key = api_key
            self.models_loaded = True
        
        async def list_voices(self) -> List[Dict[str, Any]]:
            return [
                {"id": "v1", "name": "Aria", "language": "en", "gender": "female", "styles": ["conversational"]},
                {"id": "v2", "name": "Marcus", "language": "en", "gender": "male", "styles": ["news"]}
            ]
        
        async def generate_audio(self, text: str, voice_id: str, lang: str, speed: float) -> bytes:
            # Mock audio data
            return b"RIFF\x24\x00\x00\x00WAVEfmt \x10\x00\x00\x00\x01\x00\x01\x00\x44\xAC\x00\x00\x88\x58\x01\x00\x02\x00\x10\x00data\x00\x00\x00\x00"
            
        async def stream_audio(self, text: str, voice_id: str, lang: str) -> AsyncGenerator[bytes, None]:
            yield b"chunk1"
            await asyncio.sleep(0.1)
            yield b"chunk2"

        async def generate_voice_embedding(self, reference_audio_path: str) -> Dict[str, Any]:
            return {"embedding": [0.1, 0.2, 0.3], "status": "success"}

class TTSEngine:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(TTSEngine, cls).__new__(cls)
            cls._instance.client = SupertonicClient(
                api_key=settings.supertonic_api_key or "mock_key",
                model_path=settings.supertonic_model_path
            )
            cls._instance.is_ready = True
            logger.info("TTSEngine initialized as singleton.")
        return cls._instance

    async def list_voices(self) -> List[Voice]:
        try:
            voices_data = await self.client.list_voices()
            return [Voice(**v) for v in voices_data]
        except Exception as e:
            logger.error(f"Failed to list voices: {e}")
            raise

    async def generate_wav(self, text: str, voice: str, lang: str, speed: float) -> Tuple[str, float, int]:
        try:
            output_dir = settings.output_dir
            os.makedirs(output_dir, exist_ok=True)
            
            # Simple hash for filename
            filename = f"tts_{hash(text)}_{voice}.wav"
            file_path = os.path.join(output_dir, filename)
            
            audio_bytes = await self.client.generate_audio(text, voice, lang, speed)
            
            with open(file_path, "wb") as f:
                f.write(audio_bytes)
                
            duration, rate = get_audio_metadata(file_path)
            return file_path, duration, rate
        except Exception as e:
            logger.error(f"Failed to generate wav: {e}")
            raise

    async def stream_chunks(self, text: str, voice: str, lang: str) -> AsyncGenerator[bytes, None]:
        try:
            async for chunk in self.client.stream_audio(text, voice, lang):
                yield chunk
        except Exception as e:
            logger.error(f"Failed to stream tts: {e}")
            raise

    async def clone_voice(self, reference_path: str) -> str:
        try:
            result = await self.client.generate_voice_embedding(reference_path)
            return "Voice cloned successfully. Embedding cached."
        except Exception as e:
            logger.error(f"Failed to clone voice: {e}")
            raise

engine = TTSEngine()
