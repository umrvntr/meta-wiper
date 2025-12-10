import os
import threading
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from tkinterdnd2 import DND_FILES, TkinterDnD
from PIL import Image, ImageOps

class MetadataWiperApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Metadata Wiper")
        self.root.geometry("600x450")
        self.root.configure(bg="#f0f0f0")

        # --- 1. Define Output Folder (Inside the program's folder) ---
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.output_dir = os.path.join(self.base_dir, "Cleaned_Files")
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

        # --- 2. UI Layout ---
        
        # Title Label
        title_lbl = tk.Label(root, text="Metadata Wiper", font=("Helvetica", 16, "bold"), bg="#f0f0f0", fg="#333")
        title_lbl.pack(pady=15)

        # Drag & Drop Zone
        self.drop_frame = tk.LabelFrame(root, text=" Drop Zone ", font=("Arial", 10), bg="white", width=500, height=150)
        self.drop_frame.pack(pady=10, padx=20, fill="x")
        self.drop_frame.pack_propagate(False) # Stop frame from shrinking

        self.drop_label = tk.Label(
            self.drop_frame, 
            text="Drag & Drop files here\nOR\nClick 'Select Files' below", 
            font=("Arial", 12), fg="#888", bg="white"
        )
        self.drop_label.pack(expand=True, fill="both")

        # Enable Drag and Drop on the label
        self.drop_label.drop_target_register(DND_FILES)
        self.drop_label.dnd_bind('<<Drop>>', self.handle_drop)

        # Buttons
        btn_frame = tk.Frame(root, bg="#f0f0f0")
        btn_frame.pack(pady=10)

        self.select_btn = tk.Button(btn_frame, text="Select Files", command=self.select_files, width=15, bg="#007bff", fg="white", font=("Arial", 10, "bold"))
        self.select_btn.pack(side="left", padx=10)

        self.open_folder_btn = tk.Button(btn_frame, text="Open Output Folder", command=self.open_output_folder, width=20)
        self.open_folder_btn.pack(side="left", padx=10)

        # Log Area
        self.log_area = scrolledtext.ScrolledText(root, height=8, state='disabled', font=("Consolas", 9))
        self.log_area.pack(pady=10, padx=20, fill="both", expand=True)

        self.log("Ready. Output folder: " + self.output_dir)

    # --- 3. Logic Handlers ---

    def log(self, message):
        """Updates the text box with status messages"""
        self.log_area.config(state='normal')
        self.log_area.insert(tk.END, message + "\n")
        self.log_area.see(tk.END)
        self.log_area.config(state='disabled')

    def select_files(self):
        """Standard file dialog selection"""
        files = filedialog.askopenfilenames(title="Select Images or Videos")
        if files:
            self.start_processing_thread(files)

    def handle_drop(self, event):
        """Handle Drag & Drop event"""
        # tkinterdnd2 returns a string of paths enclosed in {} if they have spaces
        raw_data = event.data
        if raw_data.startswith('{') and raw_data.endswith('}'):
             # Basic parsing for Windows paths with spaces
             files = self.parse_dnd_paths(raw_data)
        else:
             files = raw_data.split()
        
        self.start_processing_thread(files)

    def parse_dnd_paths(self, data):
        """Helper to parse complex drag-and-drop strings"""
        # This regex split is often needed for DND on Windows
        import re
        # This pattern matches items inside {} or standard items
        paths = re.findall(r'\{.*?\}|\S+', data)
        cleaned_paths = [p.strip('{}') for p in paths]
        return cleaned_paths

    def start_processing_thread(self, files):
        """Run processing in a separate thread to keep UI responsive"""
        threading.Thread(target=self.process_files, args=(files,), daemon=True).run()

    def process_files(self, file_paths):
        self.log(f"--- Processing {len(file_paths)} file(s) ---")
        
        img_exts = ('.jpg', '.jpeg', '.png', '.tiff', '.webp')
        vid_exts = ('.mp4', '.mov', '.mkv', '.avi')

        for file_path in file_paths:
            if not os.path.isfile(file_path): continue

            filename = os.path.basename(file_path)
            output_path = os.path.join(self.output_dir, filename)

            if filename.lower().endswith(img_exts):
                self.clean_image(file_path, output_path)
            elif filename.lower().endswith(vid_exts):
                self.clean_video(file_path, output_path)
            else:
                self.log(f"[SKIP] Unsupported format: {filename}")

        self.log("--- Done ---")
        messagebox.showinfo("Complete", "Processing finished!")

    # --- 4. Cleaning Functions (Backend) ---

    def clean_image(self, input_path, output_path):
        try:
            with Image.open(input_path) as img:
                img = ImageOps.exif_transpose(img)
                # Save without extra parameters implies no metadata
                img.save(output_path, quality=100, optimize=True)
                self.log(f"[IMG] Cleaned: {os.path.basename(input_path)}")
        except Exception as e:
            self.log(f"[ERR] Image failed: {e}")

    def clean_video(self, input_path, output_path):
        try:
            cmd = [
                'ffmpeg', '-i', input_path, 
                '-map_metadata', '-1', 
                '-c:v', 'copy', '-c:a', 'copy', 
                output_path, '-y', '-hide_banner', '-loglevel', 'error'
            ]
            # Startupinfo hides the console window on Windows
            startupinfo = None
            if os.name == 'nt':
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            
            subprocess.run(cmd, check=True, startupinfo=startupinfo)
            self.log(f"[VID] Cleaned: {os.path.basename(input_path)}")
        except Exception as e:
            self.log(f"[ERR] Video failed (FFmpeg installed?): {e}")

    def open_output_folder(self):
        """Opens the output folder in file explorer"""
        if os.name == 'nt': # Windows
            os.startfile(self.output_dir)
        elif os.name == 'posix': # Mac/Linux
            subprocess.call(['open', self.output_dir] if os.uname().sysname == 'Darwin' else ['xdg-open', self.output_dir])

if __name__ == "__main__":
    # Initialize TkinterDnD instead of standard Tk
    root = TkinterDnD.Tk()
    app = MetadataWiperApp(root)
    root.mainloop()