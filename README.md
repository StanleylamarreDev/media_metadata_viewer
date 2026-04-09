# Media Metadata Viewer

A Python desktop application built with **PyQt5** to view media file metadata.

## Features
- **Browse Directories**: Select any folder to view its contents.
- **Media Filtering**: Automatically filters for supported image, video, and audio files.
- **Detailed Metadata**: View file details such as:
    - Filename and Location
    - File Type and Size
    - Resolution and Dimensions (Images/Video)
    - Duration (Audio/Video)
    - Title / Tags
- **Dark Mode Friendly**: Clean, modern interface.

## Requirements
- Python 3.x
- PyQt5
- Pillow
- opencv-python
- tinytag

## Installation

1. **Clone or Download** the repository to your local machine.
2. **Navigate** to the project directory:
   ```bash
   cd media_metadata_viewer
   ```
3. **Create a Virtual Environment** (Recommended):
   ```bash
   python3 -m venv venv
   ```
4. **Activate the Virtual Environment**:
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
5. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Ensure your virtual environment is activated.
2. Run the application:
   ```bash
   python main.py
   ```
   *Note: If you are seeing `ModuleNotFoundError: No module named 'PyQt5'`, make sure you are running python from the virtual environment where you installed the requirements.*

## Troubleshooting

- **"No module named 'PyQt5'"**: This usually means you haven't activated the virtual environment or installed the requirements in the current environment. Check `which python` (macOS/Linux) or `where python` (Windows) to verify paths.
- **Video Metadata Issues**: If some video metadata is missing, ensure `opencv-python` is correctly installed.
