🧹 Metadata Wiper

A local desktop GUI tool for permanently removing metadata from images and videos.
Built with Python + Tkinter, featuring drag & drop, batch processing, and zero internet usage.

⚠️ This project is designed to run ONLY inside a .venv virtual environment.
Do not install dependencies globally.

✅ Requirements

Python 3.9+

Virtual environment (.venv)

FFmpeg (required for video metadata removal)

🧪 1. Create & Activate .venv (MANDATORY)
Windows (PowerShell)
python -m venv .venv
.venv\Scripts\activate

macOS / Linux
python3 -m venv .venv
source .venv/bin/activate


You must see the environment prefix:

(.venv)


If you don’t — stop and activate it.

📦 2. Install Dependencies (inside .venv)
pip install -r requirements.txt


Required packages are listed in requirements.txt.

🎥 3. Install FFmpeg (Required for Videos)
Windows

Download from https://ffmpeg.org

Add ffmpeg/bin to PATH

macOS
brew install ffmpeg

Linux
sudo apt install ffmpeg


Verify:

ffmpeg -version

▶️ 4. Run the Application
python wiper.py

🖱 How to Use

Drag & drop image or video files into the window
or

Click Select Files

Cleaned versions are written to:

Cleaned_Files/


Click Open Output Folder to view results

🗂 Supported Formats
Images

.jpg, .jpeg

.png

.tiff

.webp

Videos

.mp4

.mov

.mkv

.avi

Unsupported files are skipped safely.

🧠 How Cleaning Works
Images

Loaded via Pillow

EXIF orientation normalized

Re-saved without metadata

No quality degradation

Videos

Processed with FFmpeg:

-map_metadata -1

Stream copy (no re-encode)

Fast and lossless

🔐 Privacy & Safety

✅ Fully offline

✅ No telemetry

✅ No cloud

✅ No logging outside app

✅ Files never leave your machine

🛠 Troubleshooting
❌ Video cleaning fails

FFmpeg not installed or not in PATH

❌ Drag & drop doesn’t work

Ensure tkinterdnd2 installed inside .venv

Restart app after install

❌ App won’t start

Confirm .venv is active

Do not run with system Python

📂 Project Structure
metadata-wiper/
│
├── .venv/                # REQUIRED
├── wiper.py
├── requirements.txt
├── Cleaned_Files/        # Auto-created
└── README.md

🧾 License

Free to use, modify, and redistribute.
No warranty.