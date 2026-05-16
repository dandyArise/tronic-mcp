from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class Voice(BaseModel):
    id: str
    name: str
    language: str
    gender: Optional[str] = None
    styles: List[str] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class TTSRequest(BaseModel):
    text: str
    voice: str
    lang: str
    speed: float = 1.0

class TTSResponse(BaseModel):
    wav_path: str
    duration: float
    sample_rate: int

class SaveMP3Request(BaseModel):
    text: str
    voice: str
    lang: str
    filename: str

class CloneVoiceRequest(BaseModel):
    reference_audio_path: str

class HealthCheckResponse(BaseModel):
    status: str
    model_loaded: bool
    gpu_available: bool
    inference_latency_ms: Optional[float] = None
    memory_usage_mb: Optional[float] = None
