"""
Text-to-Speech Engine Module
Provides abstraction layer for multiple TTS engines.
"""
import os
import tempfile
import threading
from abc import ABC, abstractmethod
from typing import Optional, Callable
import pyttsx3
from gtts import gTTS
import pygame


class TTSEngine(ABC):
    """Abstract base class for TTS engines."""
    
    def __init__(self):
        self.is_speaking = False
        self.is_paused = False
        self._stop_requested = False
        
    @abstractmethod
    def speak(self, text: str, on_complete: Optional[Callable] = None):
        """Speak the given text."""
        pass
    
    @abstractmethod
    def pause(self):
        """Pause speech."""
        pass
    
    @abstractmethod
    def resume(self):
        """Resume speech."""
        pass
    
    @abstractmethod
    def stop(self):
        """Stop speech."""
        pass
    
    @abstractmethod
    def set_rate(self, rate: int):
        """Set speech rate."""
        pass
    
    @abstractmethod
    def set_volume(self, volume: float):
        """Set volume (0.0 to 1.0)."""
        pass
    
    @abstractmethod
    def get_available_voices(self) -> list:
        """Get list of available voices."""
        pass


class Pyttsx3Engine(TTSEngine):
    """TTS engine using pyttsx3 (offline, system voices)."""
    
    def __init__(self):
        super().__init__()
        self.engine = pyttsx3.init()
        self._speech_thread = None
        
    def speak(self, text: str, on_complete: Optional[Callable] = None):
        """Speak using pyttsx3."""
        if self._speech_thread and self._speech_thread.is_alive():
            self.stop()
        
        self.is_speaking = True
        self._stop_requested = False
        
        def _speak():
            try:
                self.engine.say(text)
                self.engine.runAndWait()
                self.is_speaking = False
                if on_complete and not self._stop_requested:
                    on_complete()
            except Exception as e:
                print(f"Speech error: {e}")
                self.is_speaking = False
        
        self._speech_thread = threading.Thread(target=_speak, daemon=True)
        self._speech_thread.start()
    
    def pause(self):
        """Pyttsx3 doesn't support pause/resume natively."""
        pass
    
    def resume(self):
        """Pyttsx3 doesn't support pause/resume natively."""
        pass
    
    def stop(self):
        """Stop speech."""
        self._stop_requested = True
        try:
            self.engine.stop()
        except:
            pass
        self.is_speaking = False
    
    def set_rate(self, rate: int):
        """Set speech rate (words per minute)."""
        self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume: float):
        """Set volume (0.0 to 1.0)."""
        self.engine.setProperty('volume', volume)
    
    def get_available_voices(self) -> list:
        """Get available system voices."""
        voices = self.engine.getProperty('voices')
        return [{'id': v.id, 'name': v.name} for v in voices]


class GTTSEngine(TTSEngine):
    """TTS engine using Google Text-to-Speech (requires internet)."""
    
    def __init__(self):
        super().__init__()
        pygame.mixer.init()
        self._temp_file = None
        self._speech_thread = None
        
    def speak(self, text: str, on_complete: Optional[Callable] = None):
        """Speak using gTTS and pygame."""
        if self._speech_thread and self._speech_thread.is_alive():
            self.stop()
        
        self.is_speaking = True
        self._stop_requested = False
        
        def _speak():
            try:
                # Generate speech
                tts = gTTS(text=text, lang='en', slow=False)
                self._temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
                tts.save(self._temp_file.name)
                
                # Play audio
                pygame.mixer.music.load(self._temp_file.name)
                pygame.mixer.music.play()
                
                # Wait for completion
                while pygame.mixer.music.get_busy() and not self._stop_requested:
                    pygame.time.Clock().tick(10)
                
                self.is_speaking = False
                
                # Cleanup
                try:
                    os.unlink(self._temp_file.name)
                except:
                    pass
                
                if on_complete and not self._stop_requested:
                    on_complete()
                    
            except Exception as e:
                print(f"Speech error: {e}")
                self.is_speaking = False
        
        self._speech_thread = threading.Thread(target=_speak, daemon=True)
        self._speech_thread.start()
    
    def pause(self):
        """Pause playback."""
        if self.is_speaking:
            pygame.mixer.music.pause()
            self.is_paused = True
    
    def resume(self):
        """Resume playback."""
        if self.is_paused:
            pygame.mixer.music.unpause()
            self.is_paused = False
    
    def stop(self):
        """Stop playback."""
        self._stop_requested = True
        pygame.mixer.music.stop()
        self.is_speaking = False
        self.is_paused = False
    
    def set_rate(self, rate: int):
        """gTTS doesn't support rate adjustment."""
        pass
    
    def set_volume(self, volume: float):
        """Set volume."""
        pygame.mixer.music.set_volume(volume)
    
    def get_available_voices(self) -> list:
        """gTTS has limited voice options."""
        return [{'id': 'en', 'name': 'English (US)'}]


class TTSManager:
    """Manages multiple TTS engines."""
    
    ENGINES = {
        'Pyttsx3 (Offline)': Pyttsx3Engine,
        'Google TTS (Online)': GTTSEngine,
    }
    
    def __init__(self):
        self.current_engine: Optional[TTSEngine] = None
        self.current_engine_name: Optional[str] = None
    
    def set_engine(self, engine_name: str):
        """Switch to a different TTS engine."""
        if self.current_engine:
            self.current_engine.stop()
        
        if engine_name in self.ENGINES:
            self.current_engine = self.ENGINES[engine_name]()
            self.current_engine_name = engine_name
    
    def get_engine_names(self) -> list:
        """Get list of available engine names."""
        return list(self.ENGINES.keys())
    
    def speak(self, text: str, on_complete: Optional[Callable] = None):
        """Speak using current engine."""
        if self.current_engine:
            self.current_engine.speak(text, on_complete)
    
    def pause(self):
        """Pause current engine."""
        if self.current_engine:
            self.current_engine.pause()
    
    def resume(self):
        """Resume current engine."""
        if self.current_engine:
            self.current_engine.resume()
    
    def stop(self):
        """Stop current engine."""
        if self.current_engine:
            self.current_engine.stop()
    
    def set_rate(self, rate: int):
        """Set speech rate."""
        if self.current_engine:
            self.current_engine.set_rate(rate)
    
    def set_volume(self, volume: float):
        """Set volume."""
        if self.current_engine:
            self.current_engine.set_volume(volume)
    
    def is_speaking(self) -> bool:
        """Check if currently speaking."""
        return self.current_engine.is_speaking if self.current_engine else False
    
    def is_paused(self) -> bool:
        """Check if currently paused."""
        return self.current_engine.is_paused if self.current_engine else False
