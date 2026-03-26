"""Preload Whisper model to cache it before server startup."""

import whisper
import sys
from pathlib import Path

# Add app directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from app.config import settings
from app.logger import setup_logging

# Setup logging
logger = setup_logging()


def preload() -> None:
    """
    Preload Whisper model to cache it before server startup.
    
    This allows the server to start transcription immediately 
    without waiting for model download.
    """
    logger.info(f"Checking/Downloading Whisper '{settings.WHISPER_MODEL}' model...")
    logger.info("This allows the server to start transcription immediately without waiting for download.")
    logger.info("Model size is approximately 3GB.")
    
    try:
        # This will download the model to the default cache location
        model = whisper.load_model(settings.WHISPER_MODEL)
        logger.info(f"Success! Model '{settings.WHISPER_MODEL}' is downloaded and ready.")
    except Exception as e:
        logger.error(f"Error downloading model: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    preload()
