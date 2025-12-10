# 🧹 Metadata Wiper

A local desktop GUI tool for **permanently removing metadata from images and videos**.
Built with **Python + Tkinter**, featuring **drag & drop**, batch processing, and **100% offline operation**.

> ⚠️ **This project MUST be run inside a `.venv` virtual environment.**  
> Do **NOT** install dependencies globally.

---

## ✅ Requirements

- **Python 3.9+**
- **Virtual environment (`.venv`) — mandatory**
- **FFmpeg** (required for video metadata removal)

---

## 🚨 Important Rule

This project is **designed to run only inside a `.venv`**.

If you run it with system Python, things may break  
(`tkinterdnd2`, Pillow, or FFmpeg bindings).

---

## 🧪 1. Create & Activate `.venv` (MANDATORY)

### Windows (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\activate
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

✅ You must see:
```
(.venv)
```

If you don’t — **stop and activate it**.

---

## 📦 2. Install Dependencies (inside `.venv` only)

```bash
pip install -r requirements.txt
```

`requirements.txt`:
```txt
Pillow>=10.0.0
tkinterdnd2>=0.3.0
```

---

## 🎥 3. Install FFmpeg (Required for Videos)

### Windows
1. Download from https://ffmpeg.org
2. Extract it
3. Add `ffmpeg/bin` to system **PATH**

### macOS
```bash
brew install ffmpeg
```

### Linux
```bash
sudo apt install ffmpeg
```

Verify installation:
```bash
ffmpeg -version
```

If this fails, video metadata cleaning will not work.

---

## ▶️ 4. Run the Application

```bash
python wiper.py
```

A desktop window will open.

---

## 🖱 How to Use

1. **Drag & drop** image or video files into the window  
   **or**
2. Click **Select Files**
3. Files are processed in the background
4. Cleaned versions are saved into:
   ```
   Cleaned_Files/
   ```
5. Click **Open Output Folder** to view results

---

## 🗂 Supported Formats

### 🖼 Images
- `.jpg`, `.jpeg`
- `.png`
- `.tiff`
- `.webp`

### 🎥 Videos
- `.mp4`
- `.mov`
- `.mkv`
- `.avi`

Unsupported files are **skipped safely**.

---

## 🧠 How Metadata Cleaning Works

### 🖼 Images
- Loaded via Pillow
- EXIF orientation normalized
- Image re-saved **without metadata**
- No quality degradation

### 🎥 Videos
- Processed using FFmpeg
- Metadata stripped using:
  ```bash
  -map_metadata -1
  ```
- Video & audio streams copied (no re-encode)
- Fast and lossless

---

## 🔐 Privacy & Security

- ✅ Fully offline
- ✅ No telemetry
- ✅ No internet access
- ✅ No cloud uploads

---

## 🗂 Project Structure

```text
metadata-wiper/
│
├── .venv/                # REQUIRED
├── wiper.py
├── requirements.txt
├── Cleaned_Files/        # Auto-generated output
└── README.md
```

---

## 🧾 License

Free to use, modify, and redistribute.  
No warranty. Use at your own risk.

