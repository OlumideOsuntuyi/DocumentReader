"""
Document Reader Module
Handles loading and extracting text from various document formats.
"""
import os
from typing import Optional
from docx import Document
import PyPDF2
import pdfplumber


class DocumentLoader:
    """Handles loading text from various document formats."""
    
    SUPPORTED_FORMATS = ['.txt', '.docx', '.pdf']
    
    @staticmethod
    def load_document(file_path: str) -> tuple[Optional[str], Optional[str]]:
        """
        Load text from a document file.
        
        Args:
            file_path: Path to the document file
            
        Returns:
            Tuple of (text_content, error_message)
        """
        if not os.path.exists(file_path):
            return None, "File not found"
        
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext not in DocumentLoader.SUPPORTED_FORMATS:
            return None, f"Unsupported file format: {file_ext}"
        
        try:
            if file_ext == '.txt':
                return DocumentLoader._load_txt(file_path)
            elif file_ext == '.docx':
                return DocumentLoader._load_docx(file_path)
            elif file_ext == '.pdf':
                return DocumentLoader._load_pdf(file_path)
        except Exception as e:
            return None, f"Error loading document: {str(e)}"
    
    @staticmethod
    def _load_txt(file_path: str) -> tuple[str, None]:
        """Load text from a .txt file."""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        return content, None
    
    @staticmethod
    def _load_docx(file_path: str) -> tuple[str, None]:
        """Load text from a .docx file."""
        doc = Document(file_path)
        paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
        content = '\n\n'.join(paragraphs)
        return content, None
    
    @staticmethod
    def _load_pdf(file_path: str) -> tuple[str, None]:
        """Load text from a .pdf file using pdfplumber (better text extraction)."""
        text_parts = []
        
        try:
            # Try pdfplumber first (better for complex PDFs)
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        text_parts.append(text)
        except Exception:
            # Fallback to PyPDF2
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text = page.extract_text()
                    if text:
                        text_parts.append(text)
        
        content = '\n\n'.join(text_parts)
        return content, None
    
    @staticmethod
    def get_file_info(file_path: str) -> dict:
        """Get information about the document file."""
        if not os.path.exists(file_path):
            return {}
        
        file_stat = os.stat(file_path)
        file_ext = os.path.splitext(file_path)[1].lower()
        
        return {
            'name': os.path.basename(file_path),
            'size': file_stat.st_size,
            'format': file_ext,
            'path': file_path
        }
