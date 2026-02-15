# 📖 DocumentReader

A modern, feature-rich Text-to-Speech (TTS) application for reading documents aloud. Built with Python and Tkinter, DocumentReader supports multiple document formats and TTS engines, providing a seamless reading experience.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

### 📄 Document Support
- **Multiple Formats**: Read `.txt`, `.docx`, and `.pdf` files
- **Smart Text Extraction**: Intelligent parsing for different document types
- **Document Preview**: View document content before reading
- **Selection Reading**: Read specific portions of text

### 🎙️ Text-to-Speech Engines
- **Pyttsx3 (Offline)**: System-native voices, works without internet
- **Google TTS (Online)**: High-quality cloud-based speech synthesis
- **Easy Switching**: Change engines on-the-fly

### 🎛️ Comprehensive Controls
- **Playback Controls**: Play, Pause, Resume, and Stop
- **Speed Adjustment**: Customize reading speed (50-300 words per minute)
- **Volume Control**: Adjust audio output level
- **Selection Reading**: Read only highlighted text portions

### 🎨 Modern User Interface
- **Clean Design**: Intuitive, easy-to-use interface
- **Responsive Layout**: Adapts to different window sizes
- **Real-time Status**: Live feedback on application state
- **Document Information**: Display file details, word count, and character count

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Download
```bash
# Download the DocumentReader folder to your computer
cd DocumentReader
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Manual Installation (if needed)
```bash
pip install python-docx PyPDF2 pdfplumber pyttsx3 gTTS pygame pillow requests
```

### Platform-Specific Notes

#### Windows
- Pyttsx3 uses SAPI5 voices (built into Windows)
- No additional setup required

#### macOS
- Pyttsx3 uses NSSpeechSynthesizer
- May need to install system voices via System Preferences

#### Linux
- Pyttsx3 requires espeak or espeak-ng:
  ```bash
  # Ubuntu/Debian
  sudo apt-get install espeak
  
  # Fedora
  sudo dnf install espeak
  
  # Arch
  sudo pacman -S espeak
  ```

## 🎯 Usage

### Starting the Application
```bash
python main.py
```

Or run the GUI directly:
```bash
python gui.py
```

### Basic Workflow

1. **Launch Application**: Run `python main.py`
2. **Load Document**: Click "📁 Load Document" and select your file
3. **Select TTS Engine**: Choose from the dropdown menu
4. **Adjust Settings**: Set speed and volume to your preference
5. **Start Reading**: Click "▶️ Play" to begin

### Reading Options

#### Full Document
1. Load a document
2. Click "▶️ Play" to read the entire document

#### Selected Text
1. Highlight any text in the preview area
2. Click "🎯 Read Selection" to read only that portion

### Playback Controls
- **Play (▶️)**: Start reading from the beginning
- **Pause (⏸️)**: Pause/resume playback (Google TTS only)
- **Stop (⏹️)**: Stop reading and reset
- **Read Selection (🎯)**: Read highlighted text

## 📋 Supported Formats

### Text Files (.txt)
- Plain text documents
- UTF-8 encoding support
- Handles various text encodings

### Word Documents (.docx)
- Microsoft Word 2007+ format
- Extracts text from paragraphs
- Preserves document structure

### PDF Files (.pdf)
- Adobe PDF format
- Uses advanced extraction (pdfplumber)
- Fallback to PyPDF2 for compatibility
- Handles both text-based and scanned PDFs

## ⚙️ Configuration

### TTS Engines

#### Pyttsx3 (Offline)
- **Pros**: Works offline, fast, multiple system voices
- **Cons**: Voice quality depends on system
- **Speed Control**: ✅ Supported
- **Pause/Resume**: ❌ Not supported

#### Google TTS (Online)
- **Pros**: High-quality voices, natural sound
- **Cons**: Requires internet connection
- **Speed Control**: ❌ Not supported (fixed speed)
- **Pause/Resume**: ✅ Supported

### Customization

#### Adjust Speech Speed
- Use the speed slider (50-300 wpm)
- Default: 150 words per minute
- Applies to Pyttsx3 engine

#### Adjust Volume
- Use the volume slider (0-100%)
- Default: 100%
- Applies to all engines

## 🏗️ Project Structure

```
DocumentReader/
├── main.py              # Application entry point
├── gui.py               # GUI implementation
├── document_reader.py   # Document loading logic
├── tts_engine.py        # TTS engine abstraction
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🔧 Troubleshooting

### Common Issues

#### "Module not found" Error
```bash
# Reinstall all dependencies
pip install -r requirements.txt --upgrade
```

#### No Audio Output
- Check system volume settings
- Verify audio device is connected
- Try switching TTS engines

#### PDF Reading Issues
- Ensure PDF is text-based (not scanned)
- Try OCR software for scanned PDFs
- Some PDFs may have text extraction restrictions

#### Pyttsx3 Not Working (Linux)
```bash
# Install espeak
sudo apt-get install espeak

# Or espeak-ng for better quality
sudo apt-get install espeak-ng
```

#### Google TTS Connection Error
- Check internet connection
- Verify firewall settings
- Try again after a moment (rate limiting)

## 🛠️ Development

### Adding New TTS Engines

1. Create a new engine class inheriting from `TTSEngine` in `tts_engine.py`:
```python
class MyNewEngine(TTSEngine):
    def __init__(self):
        super().__init__()
        # Initialize your engine
    
    def speak(self, text, on_complete=None):
        # Implementation
        pass
    
    # Implement other required methods
```

2. Register in `TTSManager.ENGINES`:
```python
ENGINES = {
    'Pyttsx3 (Offline)': Pyttsx3Engine,
    'Google TTS (Online)': GTTSEngine,
    'My New Engine': MyNewEngine,  # Add here
}
```

### Adding New Document Formats

Add support in `document_reader.py`:
```python
SUPPORTED_FORMATS = ['.txt', '.docx', '.pdf', '.odt']  # Add format

@staticmethod
def _load_odt(file_path: str) -> tuple[str, None]:
    # Implementation
    pass
```

## 📝 Future Enhancements

- [ ] Add more TTS engine options (Amazon Polly, Azure TTS)
- [ ] Support for more document formats (ODT, RTF, EPUB)
- [ ] Bookmark and resume functionality
- [ ] Reading progress indicator
- [ ] Export audio to file (MP3, WAV)
- [ ] Custom voice selection per engine
- [ ] Dark mode theme
- [ ] Keyboard shortcuts
- [ ] Recent documents list
- [ ] Text highlighting during reading

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **pyttsx3**: Cross-platform text-to-speech library
- **gTTS**: Google Text-to-Speech
- **python-docx**: Word document processing
- **PyPDF2 & pdfplumber**: PDF text extraction
- **pygame**: Audio playback
- **Tkinter**: GUI framework

## 📧 Support

For issues, questions, or suggestions:
- Open an issue on the project repository
- Check the troubleshooting section above
- Review existing documentation

---

**Made with ❤️ for document reading enthusiasts**
