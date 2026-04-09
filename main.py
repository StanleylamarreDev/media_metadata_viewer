import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QFileDialog, QListWidget, QScrollArea, QFrame)
from PyQt5.QtCore import Qt
from metadata_utils import get_file_info, is_media_file

class MediaMetadataViewer(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Media Metadata Viewer")
        self.setGeometry(100, 100, 900, 600)

        # Central Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main Layout
        main_layout = QHBoxLayout(central_widget)

        # --- Sidebar ---
        sidebar_layout = QVBoxLayout()
        
        # Logo/Title
        self.logo_label = QLabel("Media Viewer")
        self.logo_label.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 10px;")
        sidebar_layout.addWidget(self.logo_label)

        # Open Button
        self.open_button = QPushButton("Open Folder")
        self.open_button.clicked.connect(self.open_folder_dialog)
        sidebar_layout.addWidget(self.open_button)

        # File List
        self.file_list = QListWidget()
        self.file_list.itemClicked.connect(self.show_details)
        sidebar_layout.addWidget(self.file_list)

        # Add sidebar to main layout (stretch factor 1)
        main_layout.addLayout(sidebar_layout, 1)

        # --- Detail Area ---
        self.detail_frame = QFrame()
        self.detail_frame.setFrameShape(QFrame.StyledPanel)
        detail_layout = QVBoxLayout(self.detail_frame)
        detail_layout.setAlignment(Qt.AlignTop)

        # File Title
        self.file_title_label = QLabel("Select a file to view details")
        self.file_title_label.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px;")
        self.file_title_label.setWordWrap(True)
        detail_layout.addWidget(self.file_title_label)

        # Info Labels
        self.info_labels = {}
        fields = ["Filename", "Location", "Type", "Size", "Resolution", "Duration", "Title", "Height", "Width", "Bitrate", "Sample Rate", "Channels", "Codec", "Frame Rate", "Dimensions"] 
        #
        for field in fields:
            label_key = field.lower()
            
            # Header
            header = QLabel(f"{field}:")
            header.setStyleSheet("font-size: 14px; font-weight: bold; color: gray; margin-top: 10px;")
            detail_layout.addWidget(header)
            
            # Value
            value = QLabel("-")
            value.setStyleSheet("font-size: 16px;")
            value.setWordWrap(True)
            detail_layout.addWidget(value)
            
            self.info_labels[label_key] = value

        detail_layout.addStretch()

        # Add detail frame to main layout (stretch factor 2)
        main_layout.addWidget(self.detail_frame, 2)

        self.current_dir = ""

    def open_folder_dialog(self):
        folder_selected = QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder_selected:
            self.current_dir = folder_selected
            self.load_files()

    def load_files(self):
        self.file_list.clear()
        try:
            files = [f for f in os.listdir(self.current_dir) if is_media_file(f)]
            files.sort()

            for filename in files:
                self.file_list.addItem(filename)
                
            if not files:
                 self.file_list.addItem("No media files found.")

        except OSError as e:
            print(f"Error accessing directory: {e}")

    def show_details(self, item):
        filename = item.text()
        if filename == "No media files found.":
            return
            
        file_path = os.path.join(self.current_dir, filename)
        info = get_file_info(file_path)
        
        if info:
            self.file_title_label.setText(info.get('filename', filename))
            
            # Update labels
            self.info_labels['filename'].setText(info.get('filename', '-'))
            self.info_labels['location'].setText(info.get('location', '-'))
            self.info_labels['type'].setText(info.get('type', '-'))
            self.info_labels['size'].setText(info.get('size', '-'))
            self.info_labels['resolution'].setText(info.get('resolution', '-'))
            self.info_labels['duration'].setText(info.get('duration', '-'))
            tag_title = info.get('title', 'N/A')
            if tag_title == "N/A" or tag_title == filename:
                tag_title = "-"
            self.info_labels['title'].setText(tag_title)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Optional: Set a dark theme palette or similar to match the previous aesthetic partially, 
    # but standard PyQt look is fine for now unless requested.
    
    window = MediaMetadataViewer()
    window.show()
    sys.exit(app.exec_())
