# 🎬 Python Video Compressor – User Guide  

## 📥 Installation (for end users)
1. Download the application installer (`VideoCompressor.exe`) from the provided source.  
2. Double-click to install it on your system.  
3. Once installed, run **Video Compressor** from your Desktop or Start Menu.  

---

## ⚙️ FFmpeg Dependency  

This application uses **FFmpeg** for video compression.  

- If FFmpeg is **already bundled** with your `.exe`, no extra steps are needed.  
- If not bundled, please install it manually:  

### 🔹 Windows  
1. Download FFmpeg from [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html).  
2. Extract the ZIP file (e.g., to `C:\ffmpeg`).  
3. Add `C:\ffmpeg\bin` to your **System PATH**:  
   - Press `Win + R` → type `sysdm.cpl` → Advanced → Environment Variables.  
   - Edit **Path** → Add new → `C:\ffmpeg\bin`.  
4. Open **Command Prompt** and run:  
   ```bash
   ffmpeg -version
   ```  
   You should see version details.  

### 🔹 Linux / macOS  
Install via package manager:  
```bash
# Ubuntu/Debian
sudo apt update && sudo apt install ffmpeg -y

# macOS (Homebrew)
brew install ffmpeg
```  

---

## 🚀 Using the Application  

### 1. Select Video Files  
- Click **📂 Select Video(s)**.  
- Choose one or more video files (`.mp4`, `.mkv`, `.avi`).  
- The selected files will appear in the **"Selected Input Files"** list.  

### 2. Select Output Folder  
- Click **💾 Select Output Folder**.  
- Choose a folder where compressed videos will be saved.  

### 3. Choose Compression Settings  
- **Resolution**:  
  - `Original` → keeps the original resolution.  
  - `1080p`, `720p`, `480p` → downsamples the video.  

- **CRF (quality)**:  
  - Lower value = higher quality & larger file size.  
  - Higher value = smaller file size & lower quality.  
  - Recommended: `23`.  

### 4. Start Compression  
- Click **▶️ Start Compression**.  
- Progress bars will show:  
  - Current file progress.  
  - Batch progress (if multiple files).  

### 5. Cancel Compression  
- Click **⏹ Cancel** anytime to stop compression.  
- Already processed files remain saved.  

### 6. View Results  
- Once completed, compressed videos are saved in the selected **output folder**.  
- Filenames will be prefixed with `compressed_`.  

---

## ⚠️ Notes  
- **FFmpeg is required** for compression. Ensure it’s installed or bundled.  
- Input videos must be supported by **FFmpeg**.  
- Do not close the application while compression is running.  
