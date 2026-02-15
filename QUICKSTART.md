# 🚀 Quick Start Guide

Get up and running with DocumentReader in 5 minutes!

## Step 1: Install Dependencies (2 minutes)

Open your terminal/command prompt in the DocumentReader folder and run:

```bash
pip install -r requirements.txt
```

### Troubleshooting
If you get permission errors, try:
```bash
pip install -r requirements.txt --user
```

## Step 2: Launch the Application (30 seconds)

```bash
python main.py
```

The DocumentReader window should open.

## Step 3: Try the Sample Document (1 minute)

1. Click the **"📁 Load Document"** button
2. Navigate to and select **"sample_document.txt"**
3. The document text will appear in the preview area

## Step 4: Start Reading (30 seconds)

1. Make sure a TTS engine is selected (default: "Pyttsx3 (Offline)")
2. Click the **"▶️ Play"** button
3. Listen to the document being read aloud!

## Step 5: Experiment with Controls (1 minute)

Try these features:
- **Pause/Resume**: Click the pause button while reading
- **Speed**: Move the speed slider to read faster or slower
- **Volume**: Adjust the volume slider
- **Engine**: Switch to "Google TTS" for a different voice
- **Selection**: Highlight some text and click "🎯 Read Selection"

## 🎉 You're Ready!

Now you can load your own documents (.txt, .docx, .pdf) and enjoy hands-free reading.

## Next Steps

- Read the full [README.md](README.md) for detailed features
- Check the [Troubleshooting](#troubleshooting-quick-fixes) section if you encounter issues
- Try loading different document types

## Troubleshooting Quick Fixes

### ❌ "Module not found" Error
```bash
pip install -r requirements.txt --upgrade
```

### ❌ No Audio on Linux
```bash
sudo apt-get install espeak
```

### ❌ Google TTS Not Working
- Check your internet connection
- The first engine (Pyttsx3) works offline

## 💡 Pro Tips

1. **Best for Audiobooks**: Use Google TTS engine for most natural voice
2. **Working Offline**: Use Pyttsx3 engine (no internet needed)
3. **Long Documents**: Adjust speed higher (200+ wpm) to save time
4. **Quick Proofreading**: Read selections to check specific paragraphs
5. **Different Voices**: On Windows/Mac, Pyttsx3 offers multiple system voices

---

**Happy Reading! 📖🎧**
