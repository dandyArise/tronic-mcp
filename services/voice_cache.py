import os
import json
from loguru import logger
from config.settings import get_settings

settings = get_settings()

class VoiceCache:
    def __init__(self):
        self.cache_dir = settings.cache_dir
        os.makedirs(self.cache_dir, exist_ok=True)
        self.registry_file = os.path.join(self.cache_dir, "voice_registry.json")
        self._load_registry()

    def _load_registry(self):
        if os.path.exists(self.registry_file):
            try:
                with open(self.registry_file, 'r') as f:
                    self.registry = json.load(f)
            except Exception as e:
                logger.error(f"Failed to load voice registry: {e}")
                self.registry = {}
        else:
            self.registry = {}

    def _save_registry(self):
        try:
            with open(self.registry_file, 'w') as f:
                json.dump(self.registry, f)
        except Exception as e:
            logger.error(f"Failed to save voice registry: {e}")

    def save_embedding(self, voice_id: str, embedding_data: dict):
        self.registry[voice_id] = embedding_data
        self._save_registry()
        logger.info(f"Saved voice embedding for {voice_id}")

    def get_embedding(self, voice_id: str) -> dict:
        return self.registry.get(voice_id)

voice_cache = VoiceCache()
