"""
GUI Module for DocumentReader
Modern interface with comprehensive controls and features.
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
from document_reader import DocumentLoader
from tts_engine import TTSManager


class DocumentReaderGUI:
    """Main GUI application for DocumentReader."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("DocumentReader - Smart Text-to-Speech")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        # Initialize components
        self.tts_manager = TTSManager()
        self.document_loader = DocumentLoader()
        
        # State variables
        self.current_document = None
        self.current_text = ""
        self.current_file_path = ""
        
        # Setup GUI
        self._setup_styles()
        self._create_widgets()
        
        # Initialize with first TTS engine
        engines = self.tts_manager.get_engine_names()
        if engines:
            self.tts_manager.set_engine(engines[0])
            self.engine_var.set(engines[0])
    
    def _setup_styles(self):
        """Configure custom styles for widgets."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        bg_color = '#f0f0f0'
        accent_color = '#4a90e2'
        text_bg = '#ffffff'
        
        style.configure('TFrame', background=bg_color)
        style.configure('TLabel', background=bg_color, font=('Segoe UI', 10))
        style.configure('Title.TLabel', font=('Segoe UI', 16, 'bold'), foreground=accent_color)
        style.configure('TButton', font=('Segoe UI', 10), padding=5)
        style.configure('Accent.TButton', font=('Segoe UI', 10, 'bold'))
        
    def _create_widgets(self):
        """Create all GUI widgets."""
        # Main container
        main_container = ttk.Frame(self.root, padding="10")
        main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_container.columnconfigure(0, weight=1)
        main_container.rowconfigure(3, weight=1)
        
        # Header
        self._create_header(main_container)
        
        # Control panel
        self._create_control_panel(main_container)
        
        # Document info
        self._create_document_info(main_container)
        
        # Text display
        self._create_text_display(main_container)
        
        # Playback controls
        self._create_playback_controls(main_container)
        
        # Status bar
        self._create_status_bar(main_container)
    
    def _create_header(self, parent):
        """Create header section."""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        title_label = ttk.Label(header_frame, text="📖 DocumentReader", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, sticky=tk.W)
        
        subtitle_label = ttk.Label(header_frame, 
                                  text="Load documents and listen with high-quality text-to-speech")
        subtitle_label.grid(row=1, column=0, sticky=tk.W)
    
    def _create_control_panel(self, parent):
        """Create control panel with TTS engine selection and settings."""
        control_frame = ttk.LabelFrame(parent, text="⚙️ Controls", padding="10")
        control_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        control_frame.columnconfigure(1, weight=1)
        
        # File selection
        ttk.Label(control_frame, text="Document:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        
        file_frame = ttk.Frame(control_frame)
        file_frame.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 5))
        file_frame.columnconfigure(0, weight=1)
        
        self.file_label = ttk.Label(file_frame, text="No document loaded", 
                                    foreground='gray')
        self.file_label.grid(row=0, column=0, sticky=tk.W)
        
        load_btn = ttk.Button(control_frame, text="📁 Load Document", 
                             command=self._load_document)
        load_btn.grid(row=0, column=2, padx=5)
        
        # TTS Engine selection
        ttk.Label(control_frame, text="TTS Engine:").grid(row=1, column=0, sticky=tk.W, 
                                                         padx=(0, 5), pady=(10, 0))
        
        self.engine_var = tk.StringVar()
        engine_combo = ttk.Combobox(control_frame, textvariable=self.engine_var, 
                                   values=self.tts_manager.get_engine_names(), 
                                   state='readonly', width=20)
        engine_combo.grid(row=1, column=1, sticky=tk.W, pady=(10, 0))
        engine_combo.bind('<<ComboboxSelected>>', self._change_engine)
        
        # Speed control
        ttk.Label(control_frame, text="Speed:").grid(row=2, column=0, sticky=tk.W, 
                                                    padx=(0, 5), pady=(10, 0))
        
        speed_frame = ttk.Frame(control_frame)
        speed_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.speed_var = tk.IntVar(value=150)
        speed_scale = ttk.Scale(speed_frame, from_=50, to=300, 
                               variable=self.speed_var, orient=tk.HORIZONTAL,
                               command=self._update_speed)
        speed_scale.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        speed_frame.columnconfigure(0, weight=1)
        
        self.speed_label = ttk.Label(speed_frame, text="150 wpm")
        self.speed_label.grid(row=0, column=1)
        
        # Volume control
        ttk.Label(control_frame, text="Volume:").grid(row=3, column=0, sticky=tk.W, 
                                                     padx=(0, 5), pady=(10, 0))
        
        volume_frame = ttk.Frame(control_frame)
        volume_frame.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.volume_var = tk.DoubleVar(value=1.0)
        volume_scale = ttk.Scale(volume_frame, from_=0.0, to=1.0, 
                                variable=self.volume_var, orient=tk.HORIZONTAL,
                                command=self._update_volume)
        volume_scale.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        volume_frame.columnconfigure(0, weight=1)
        
        self.volume_label = ttk.Label(volume_frame, text="100%")
        self.volume_label.grid(row=0, column=1)
    
    def _create_document_info(self, parent):
        """Create document information display."""
        info_frame = ttk.LabelFrame(parent, text="📄 Document Information", padding="10")
        info_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.info_text = ttk.Label(info_frame, text="Load a document to see information here", 
                                   foreground='gray')
        self.info_text.grid(row=0, column=0, sticky=tk.W)
    
    def _create_text_display(self, parent):
        """Create text display area."""
        text_frame = ttk.LabelFrame(parent, text="📝 Document Content", padding="10")
        text_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)
        
        # Create text widget with scrollbar
        self.text_display = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, 
                                                     font=('Segoe UI', 11),
                                                     height=15, bg='#ffffff',
                                                     relief=tk.FLAT, borderwidth=2)
        self.text_display.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.text_display.config(state=tk.DISABLED)
    
    def _create_playback_controls(self, parent):
        """Create playback control buttons."""
        control_frame = ttk.Frame(parent)
        control_frame.grid(row=4, column=0, pady=(0, 10))
        
        # Play button
        self.play_btn = ttk.Button(control_frame, text="▶️ Play", 
                                   command=self._play, style='Accent.TButton',
                                   width=12)
        self.play_btn.grid(row=0, column=0, padx=5)
        
        # Pause button
        self.pause_btn = ttk.Button(control_frame, text="⏸️ Pause", 
                                    command=self._pause, width=12, state=tk.DISABLED)
        self.pause_btn.grid(row=0, column=1, padx=5)
        
        # Stop button
        self.stop_btn = ttk.Button(control_frame, text="⏹️ Stop", 
                                   command=self._stop, width=12, state=tk.DISABLED)
        self.stop_btn.grid(row=0, column=2, padx=5)
        
        # Read selection button
        self.read_selection_btn = ttk.Button(control_frame, text="🎯 Read Selection", 
                                            command=self._read_selection, width=15)
        self.read_selection_btn.grid(row=0, column=3, padx=5)
    
    def _create_status_bar(self, parent):
        """Create status bar."""
        status_frame = ttk.Frame(parent, relief=tk.SUNKEN, borderwidth=1)
        status_frame.grid(row=5, column=0, sticky=(tk.W, tk.E))
        
        self.status_label = ttk.Label(status_frame, text="Ready", 
                                     font=('Segoe UI', 9))
        self.status_label.grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
    
    def _load_document(self):
        """Load a document file."""
        file_path = filedialog.askopenfilename(
            title="Select Document",
            filetypes=[
                ("All Supported", "*.txt *.docx *.pdf"),
                ("Text Files", "*.txt"),
                ("Word Documents", "*.docx"),
                ("PDF Files", "*.pdf"),
                ("All Files", "*.*")
            ]
        )
        
        if not file_path:
            return
        
        self._set_status("Loading document...")
        
        # Load document
        text, error = self.document_loader.load_document(file_path)
        
        if error:
            messagebox.showerror("Error", f"Failed to load document:\n{error}")
            self._set_status("Error loading document")
            return
        
        # Update state
        self.current_file_path = file_path
        self.current_text = text
        
        # Update UI
        file_name = os.path.basename(file_path)
        self.file_label.config(text=file_name, foreground='black')
        
        # Update document info
        info = self.document_loader.get_file_info(file_path)
        word_count = len(text.split())
        char_count = len(text)
        
        info_text = f"File: {info['name']} | Size: {info['size']:,} bytes | " \
                   f"Words: {word_count:,} | Characters: {char_count:,}"
        self.info_text.config(text=info_text, foreground='black')
        
        # Display text
        self.text_display.config(state=tk.NORMAL)
        self.text_display.delete(1.0, tk.END)
        self.text_display.insert(1.0, text)
        self.text_display.config(state=tk.DISABLED)
        
        self._set_status(f"Loaded: {file_name}")
    
    def _play(self):
        """Start reading the document."""
        if not self.current_text:
            messagebox.showwarning("No Document", "Please load a document first.")
            return
        
        if not self.tts_manager.current_engine:
            messagebox.showwarning("No TTS Engine", "Please select a TTS engine.")
            return
        
        # Update button states
        self.play_btn.config(state=tk.DISABLED)
        self.pause_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.NORMAL)
        
        self._set_status("Speaking...")
        
        # Start speaking
        self.tts_manager.speak(self.current_text, on_complete=self._on_speech_complete)
    
    def _pause(self):
        """Pause/resume speech."""
        if self.tts_manager.is_paused():
            self.tts_manager.resume()
            self.pause_btn.config(text="⏸️ Pause")
            self._set_status("Speaking...")
        else:
            self.tts_manager.pause()
            self.pause_btn.config(text="▶️ Resume")
            self._set_status("Paused")
    
    def _stop(self):
        """Stop speech."""
        self.tts_manager.stop()
        self._on_speech_complete()
    
    def _read_selection(self):
        """Read selected text."""
        try:
            selected_text = self.text_display.get(tk.SEL_FIRST, tk.SEL_LAST)
            if selected_text.strip():
                self.play_btn.config(state=tk.DISABLED)
                self.pause_btn.config(state=tk.NORMAL)
                self.stop_btn.config(state=tk.NORMAL)
                self._set_status("Speaking selection...")
                self.tts_manager.speak(selected_text, on_complete=self._on_speech_complete)
            else:
                messagebox.showinfo("No Selection", "Please select some text first.")
        except tk.TclError:
            messagebox.showinfo("No Selection", "Please select some text first.")
    
    def _on_speech_complete(self):
        """Called when speech is complete."""
        self.play_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED, text="⏸️ Pause")
        self.stop_btn.config(state=tk.DISABLED)
        self._set_status("Ready")
    
    def _change_engine(self, event=None):
        """Change TTS engine."""
        engine_name = self.engine_var.get()
        self.tts_manager.set_engine(engine_name)
        self._set_status(f"Switched to: {engine_name}")
    
    def _update_speed(self, value):
        """Update speech rate."""
        rate = int(float(value))
        self.speed_label.config(text=f"{rate} wpm")
        self.tts_manager.set_rate(rate)
    
    def _update_volume(self, value):
        """Update volume."""
        volume = float(value)
        percentage = int(volume * 100)
        self.volume_label.config(text=f"{percentage}%")
        self.tts_manager.set_volume(volume)
    
    def _set_status(self, message):
        """Update status bar message."""
        self.status_label.config(text=message)
        self.root.update_idletasks()


def main():
    """Main entry point for GUI."""
    root = tk.Tk()
    app = DocumentReaderGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
