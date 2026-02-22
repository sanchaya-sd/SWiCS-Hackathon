# OCR Setup Guide (Tesseract)

The image import feature uses Tesseract OCR to extract text from images. Here's how to set it up:

## Windows

### Option 1: Automatic (Recommended)
The app will work without Tesseract, but accuracy will be limited.

### Option 2: Install Tesseract

1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer and keep default installation path
3. Update your Streamlit config to point to it:

Create or edit `~/.streamlit/config.toml`:
```
[client]
toolbarMode = "minimal"
```

Then run in PowerShell:
```powershell
$env:TESSERACT_CMD = "C:\Program Files\Tesseract-OCR\tesseract.exe"
[Environment]::SetEnvironmentVariable("TESSERACT_CMD", "C:\Program Files\Tesseract-OCR\tesseract.exe", [System.EnvironmentVariableTarget]::User)
```

4. Restart the app: `streamlit run app.py`

## macOS

```bash
brew install tesseract
```

## Linux (Ubuntu/Debian)

```bash
sudo apt-get install tesseract-ocr
```

## Verify Installation

Run this command:
```bash
tesseract --version
```

Should show version 5.0+

## Testing

1. Start the app: `streamlit run app.py`
2. Go to "📸 Import from Image" tab
3. Upload a clear image of text
4. Should see extracted text appear

## Troubleshooting

**"pytesseract.TesseractNotFoundError"**
- Tesseract is not installed or not in PATH
- Try installing via Option 1 above
- Or use the app without OCR (manual task entry still works)

**Text not extracting well**
- The image is blurry or low quality
- Text is handwritten
- Use higher resolution images
- Printed text works best

**App runs slowly on image upload**
- This is normal, OCR takes a few seconds
- Large images (>5MB) may take longer

## Privacy Note

Images are processed locally on your computer - nothing is sent to external servers.
