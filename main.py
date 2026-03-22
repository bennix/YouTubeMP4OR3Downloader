import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import yt_dlp
import threading
import os
import certifi

# Ensure Homebrew/Node.js is in PATH so yt-dlp can run JS challenges from any terminal
for p in ["/opt/homebrew/bin", "/usr/local/bin"]:
    if p not in os.environ.get("PATH", ""):
        os.environ["PATH"] = p + os.pathsep + os.environ.get("PATH", "")


# Set the appearance mode and default color theme
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # configure window
        self.title("YouTube to MP3 Downloader")
        self.geometry(f"{620}x{420}")
        self.resizable(False, False)

        # configure grid layout
        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_columnconfigure(2, weight=0)
        self.grid_rowconfigure((0, 1, 2, 3, 4, 5), weight=1)

        # UI Elements
        # URL Input
        self.url_label = ctk.CTkLabel(self, text="YouTube URL:")
        self.url_label.grid(row=0, column=0, padx=20, pady=(20, 0), sticky="w")
        
        self.url_entry = ctk.CTkEntry(self, placeholder_text="Enter YouTube URL here...")
        self.url_entry.grid(row=0, column=1, padx=(0, 10), pady=(20, 0), sticky="ew")

        # Fetch Formats Button
        self.fetch_btn = ctk.CTkButton(self, text="Fetch Formats", width=100, command=self.fetch_formats_thread)
        self.fetch_btn.grid(row=0, column=2, padx=(0, 20), pady=(20, 0), sticky="e")

        # Format Selection
        self.format_label = ctk.CTkLabel(self, text="Select Quality:")
        self.format_label.grid(row=1, column=0, padx=20, pady=10, sticky="w")

        self.format_var = ctk.StringVar(value="Best Video+Audio (Auto)")
        self.format_menu = ctk.CTkOptionMenu(self, variable=self.format_var, values=["Best Video+Audio (Auto)", "Audio Only (Best)"])
        self.format_menu.grid(row=1, column=1, columnspan=2, padx=(0, 20), pady=10, sticky="ew")

        # Output Directory Input
        self.dir_label = ctk.CTkLabel(self, text="Save To:")
        self.dir_label.grid(row=2, column=0, padx=20, pady=10, sticky="w")
        
        self.dir_entry = ctk.CTkEntry(self, placeholder_text="Select destination folder...")
        self.dir_entry.grid(row=2, column=1, padx=(0, 10), pady=10, sticky="ew")
        
        self.browse_button = ctk.CTkButton(self, text="Browse", width=100, command=self.browse_directory)
        self.browse_button.grid(row=2, column=2, padx=(0, 20), pady=10, sticky="e")

        # Browser Cookie Selection
        self.cookie_label = ctk.CTkLabel(self, text="Use Cookies From:")
        self.cookie_label.grid(row=3, column=0, padx=20, pady=0, sticky="w")

        self.browser_var = ctk.StringVar(value="None")
        self.browser_menu = ctk.CTkOptionMenu(self, variable=self.browser_var, values=["None", "safari", "chrome", "firefox", "edge", "opera", "brave"])
        self.browser_menu.grid(row=3, column=1, padx=(0, 10), pady=0, sticky="ew")

        # Progress Bar
        self.progress_bar = ctk.CTkProgressBar(self)
        self.progress_bar.grid(row=4, column=0, columnspan=3, padx=20, pady=(15, 10), sticky="ew")
        self.progress_bar.set(0)

        # Status Label
        self.status_label = ctk.CTkLabel(self, text="Ready", text_color="gray")
        self.status_label.grid(row=5, column=0, columnspan=2, padx=20, pady=(0, 20), sticky="w")

        # Download Button
        self.download_button = ctk.CTkButton(self, text="Download MP3", command=self.start_download)
        self.download_button.grid(row=5, column=2, padx=(0, 20), pady=(0, 20), sticky="e")

        # Dictionary to store format labels -> format_id mappings
        self.available_formats = {
            "Best Video+Audio (Auto)": "bestvideo[height<=720]+bestaudio/best/bestvideo+bestaudio/best/best",
            "Audio Only (Best)": "bestaudio/best"
        }

    def browse_directory(self):
        filepath = filedialog.askdirectory(initialdir=os.path.expanduser("~"))
        if filepath:
            self.dir_entry.delete(0, tk.END)
            self.dir_entry.insert(0, filepath)

    def fetch_formats_thread(self):
        url = self.url_entry.get().strip()
        browser_choice = self.browser_var.get()
        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL first.")
            return

        self.fetch_btn.configure(state="disabled")
        self.status_label.configure(text="Fetching available formats...", text_color="blue")
        threading.Thread(target=self.fetch_formats_worker, args=(url, browser_choice)).start()

    def fetch_formats_worker(self, url, browser_choice):
        os.environ['SSL_CERT_FILE'] = certifi.where() # Fix SSL cert issues on Mac
        ydl_opts = {
            'nocheckcertificate': True,
            'quiet': True,
            'extractor_args': {'youtube': ['player_client=android,ios']}
        }
        if browser_choice != "None":
            ydl_opts['cookiesfrombrowser'] = (browser_choice,)

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # process=False prevents yt-dlp from trying to select a default format and crashing!
                info = ydl.extract_info(url, download=False, process=False)
                
                if not info:
                    raise Exception("Could not extract any information from the URL.")
                
                formats = info.get('formats', [])
                if not formats:
                    raise Exception("No formats found! This may be a members-only video, DRM protected, or requires valid browser cookies.")
                
                # Default safety fallbacks
                new_options = ["Best Video+Audio (Auto)", "Audio Only (Best)"]
                self.available_formats = {
                    "Best Video+Audio (Auto)": "bestvideo[height<=720]+bestaudio/best/bestvideo+bestaudio/best/best",
                    "Audio Only (Best)": "bestaudio/best"
                }

                # Reverse formats to start with best qualities
                seen_heights = set()
                for f in reversed(formats):
                    height = f.get('height')
                    vcodec = f.get('vcodec', 'none')
                    if vcodec != 'none' and height and height not in seen_heights:
                        seen_heights.add(height)
                        ext = f.get('ext', 'mp4')
                        label = f"{height}p Video ({ext})"
                        fmt_id = f"{f.get('format_id')}+bestaudio/best"
                        new_options.append(label)
                        self.available_formats[label] = fmt_id

                self.after(0, lambda: self.update_format_menu(new_options, info.get('title', 'Video')))
        except Exception as e:
            self.after(0, lambda: self.status_label.configure(text="Failed to fetch formats", text_color="red"))
            self.after(0, lambda e=e: messagebox.showerror("Error", f"Could not fetch formats:\n{str(e)}"))
            self.after(0, lambda: self.fetch_btn.configure(state="normal"))

    def update_format_menu(self, options, title):
        self.format_menu.configure(values=options)
        self.format_var.set(options[0])
        self.status_label.configure(text=f"Fetched '{title[:30]}...'. Please select quality.", text_color="green")
        self.fetch_btn.configure(state="normal")

    def start_download(self):
        url = self.url_entry.get().strip()
        save_path = self.dir_entry.get().strip()
        browser_choice = self.browser_var.get()
        format_label = self.format_var.get()
        format_id = self.available_formats.get(format_label, "bestvideo[height<=720]+bestaudio/best")

        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL.")
            return
        if not save_path:
            messagebox.showerror("Error", "Please select a destination folder.")
            return

        self.download_button.configure(state="disabled")
        self.status_label.configure(text=f"Downloading ({format_label})...", text_color="blue")
        self.progress_bar.set(0)

        # Run download in a separate thread
        download_thread = threading.Thread(target=self.download_audio, args=(url, save_path, browser_choice, format_id))
        download_thread.start()

    def my_hook(self, d):
        if d['status'] == 'downloading':
            try:
                total_bytes = d.get('total_bytes') or d.get('total_bytes_estimate')
                if total_bytes:
                    progress = d.get('downloaded_bytes', 0) / total_bytes
                    self.after(0, self.progress_bar.set, progress)
                    
                    percent = d.get('_percent_str', 'N/A').strip()
                    speed = d.get('_speed_str', 'N/A').strip()
                    eta = d.get('_eta_str', 'N/A').strip()
                    status_text = f"Downloading: {percent} (Speed: {speed}, ETA: {eta})"
                    self.after(0, lambda text=status_text: self.status_label.configure(text=text))
            except Exception:
                pass
        elif d['status'] == 'finished':
            self.after(0, self.progress_bar.set, 1)
            self.after(0, lambda: self.status_label.configure(text="Processing audio...", text_color="orange"))

    def download_audio(self, url, save_path, browser_choice, format_id):
        os.environ['SSL_CERT_FILE'] = certifi.where() # Fix SSL cert issues on Mac
        
        ydl_opts = {
            'format': format_id,
            'outtmpl': os.path.join(save_path, '%(title)s.%(ext)s'),
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'keepvideo': True,
            'progress_hooks': [self.my_hook],
            'nocheckcertificate': True,
            'extractor_args': {'youtube': ['player_client=android,ios']}
        }

        if browser_choice != "None":
            ydl_opts['cookiesfrombrowser'] = (browser_choice,)

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            self.after(0, lambda: self.download_complete(True))
        except Exception as e:
            self.after(0, lambda error=str(e): self.download_complete(False, error))

    def download_complete(self, success, error_message=""):
        self.download_button.configure(state="normal")
        if success:
            self.status_label.configure(text="Completed successfully!", text_color="green")
            self.url_entry.delete(0, tk.END)
            self.progress_bar.set(0)
            messagebox.showinfo("Success", "Download and conversion to MP3 completed.")
        else:
            self.status_label.configure(text="Error occurred", text_color="red")
            messagebox.showerror("Download Error", f"An error occurred:\n{error_message}")


if __name__ == "__main__":
    app = App()
    app.mainloop()
