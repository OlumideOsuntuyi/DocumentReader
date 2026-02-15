"""
DocumentReader - Smart Text-to-Speech Application
Main entry point for the application.
"""
import sys
import tkinter as tk
from tkinter import messagebox


def check_dependencies():
    """Check if all required dependencies are installed."""
    missing_modules = []
    
    try:
        import docx
    except ImportError:
        missing_modules.append('python-docx')
    
    try:
        import PyPDF2
    except ImportError:
        missing_modules.append('PyPDF2')
    
    try:
        import pdfplumber
    except ImportError:
        missing_modules.append('pdfplumber')
    
    try:
        import pyttsx3
    except ImportError:
        missing_modules.append('pyttsx3')
    
    try:
        from gtts import gTTS
    except ImportError:
        missing_modules.append('gTTS')
    
    try:
        import pygame
    except ImportError:
        missing_modules.append('pygame')
    
    if missing_modules:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "Missing Dependencies",
            f"The following required modules are missing:\n\n" +
            "\n".join(f"• {module}" for module in missing_modules) +
            f"\n\nPlease install them using:\n\n" +
            f"pip install {' '.join(missing_modules)}\n\n" +
            f"Or install all requirements:\n" +
            f"pip install -r requirements.txt"
        )
        sys.exit(1)


def main():
    """Main entry point."""
    # Check dependencies
    check_dependencies()
    
    # Import and run GUI
    from gui import main as run_gui
    run_gui()


if __name__ == '__main__':
    main()
