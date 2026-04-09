import os
import mimetypes
from PIL import Image
from tinytag import TinyTag
import cv2

def get_file_info(file_path):
    """
    Extracts metadata from a media file.
    Returns a dictionary with keys: 'filename', 'location', 'size', 'type', 'resolution', 'duration', 'title'.
    """
    if not os.path.exists(file_path):
        return None

    filename = os.path.basename(file_path)
    location = os.path.abspath(file_path)
    file_size_bytes = os.path.getsize(file_path)
    file_size_mb = file_size_bytes / (1024 * 1024)
    file_type, encoding = mimetypes.guess_type(file_path)
    if not file_type:
        file_type = "Unknown"

    info = {
        "filename": filename,
        "location": location,
        "size": f"{file_size_mb:.2f} MB",
        "type": file_type,
        "resolution": "N/A",
        "duration": "N/A",
        "title": "N/A"
    }

    # Image Handling
    if file_type.startswith('image'):
        try:
            with Image.open(file_path) as img:
                info['resolution'] = f"{img.width}x{img.height}"
                info['type'] = f"Image ({img.format})"
        except Exception as e:
            print(f"Error reading image {filename}: {e}")

    # Audio Handling
    elif file_type.startswith('audio'):
        try:
            tag = TinyTag.get(file_path)
            info['duration'] = f"{tag.duration:.2f} sec" if tag.duration else "N/A"
            info['title'] = tag.title if tag.title else filename
            info['type'] = f"Audio ({os.path.splitext(filename)[1][1:].upper()})"
        except Exception as e:
            print(f"Error reading audio {filename}: {e}")

    # Video Handling
    elif file_type.startswith('video'):
        try:
            # Try TinyTag first for metadata
            tag = TinyTag.get(file_path)
            if tag.title: info['title'] = tag.title
            if tag.duration: info['duration'] = f"{tag.duration:.2f} sec" 
            
            # Use OpenCV for resolution if needed
            cap = cv2.VideoCapture(file_path)
            if cap.isOpened():
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                info['resolution'] = f"{width}x{height}"
                
                # If tinytag failed to get duration, try opencv
                if info['duration'] == "N/A":
                    fps = cap.get(cv2.CAP_PROP_FPS)
                    frame_count = cap.get(cv2.CAP_PROP_FRAME_COUNT)
                    if fps > 0:
                        duration = frame_count / fps
                        info['duration'] = f"{duration:.2f} sec"
                
                cap.release()
            
            info['type'] = f"Video ({os.path.splitext(filename)[1][1:].upper()})"
        except Exception as e:
             print(f"Error reading video {filename}: {e}")

    return info

def is_media_file(filename):
    """Checks if a file is a supported media type based on extension."""
    valid_extensions = (
        '.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff',
        '.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv',
        '.mp3', '.wav', '.flac', '.aac', '.ogg'
    )
    return not filename.startswith('.') and filename.lower().endswith(valid_extensions)
