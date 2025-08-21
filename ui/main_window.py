import os
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QPushButton, QFileDialog, QSizePolicy,
    QComboBox, QSpinBox, QProgressBar, QLabel, QListWidget, QHBoxLayout
)
from PySide6.QtCore import Qt
from core.models import CompressionSettings
from core.worker import FFmpegWorker
from ui.message_box import show_message


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🎬 Video Compressor")
        self.resize(600, 520)

        main_layout = QVBoxLayout()

        # Input selection
        self.btn_input = QPushButton("📂 Select Video(s)")
        main_layout.addWidget(self.btn_input)

        self.input_list = QListWidget()
        self.input_list.setMinimumHeight(120)  # ensures it's always visible
        self.input_list.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Expanding
        )
        main_layout.addWidget(QLabel("Selected Input Files:"))
        self.input_list.setStyleSheet("color: gray; font-style: italic;")
        main_layout.addWidget(self.input_list)

        # Output selection
        self.btn_output = QPushButton("💾 Select Output Folder")
        main_layout.addWidget(self.btn_output)

        self.output_label = QLabel("Output folder: Not selected")
        self.output_label.setStyleSheet("color: gray; font-style: italic;")
        main_layout.addWidget(self.output_label)

        # Resolution dropdown
        self.resolution_box = QComboBox()
        self.resolution_box.addItems(["Original", "1080p", "720p", "480p"])
        res_layout = QHBoxLayout()
        res_layout.addWidget(QLabel("Resolution:"))
        res_layout.addWidget(self.resolution_box)
        main_layout.addLayout(res_layout)

        # CRF spinbox
        self.crf_box = QSpinBox()
        self.crf_box.setRange(15, 40)
        self.crf_box.setValue(23)
        crf_layout = QHBoxLayout()
        crf_layout.addWidget(QLabel("CRF (quality):"))
        crf_layout.addWidget(self.crf_box)
        main_layout.addLayout(crf_layout)

        # Progress bars
        self.file_progress = QProgressBar()
        self.file_progress.setFormat("Current File: %p%")
        self.file_progress.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.file_progress)

        self.batch_progress = QProgressBar()
        self.batch_progress.setFormat("Batch Progress: %p%")
        self.batch_progress.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.batch_progress)

        # Start + Cancel buttons
        btn_layout = QHBoxLayout()
        self.btn_start = QPushButton("▶️ Start Compression")
        self.btn_start.setStyleSheet("padding: 10px; font-size: 14px; font-weight: bold;")
        btn_layout.addWidget(self.btn_start)

        self.btn_cancel = QPushButton("⏹ Cancel")
        self.btn_cancel.setEnabled(False)
        self.btn_cancel.setStyleSheet("padding: 10px; font-size: 14px; font-weight: bold; background:#FF8488;")
        btn_layout.addWidget(self.btn_cancel)

        main_layout.addLayout(btn_layout)

        # Container widget
        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

        # Apply stylesheet
        self.setStyleSheet("""
            QWidget {
                font-size: 13px;
                background-color: #fdfdfd;
            }

            QPushButton {
                border: 1px solid #ccc;
                border-radius: 8px;
                padding: 10px 18px;
                font-size: 14px;
                font-weight: bold;
                color: #333;
                background-color: #eaf4fc;   /* light blue */
            }
            QPushButton:hover {
                background-color: #d6e9f9;
            }
            QPushButton:pressed {
                background-color: #c3def5;
            }

            QPushButton#cancelBtn {
                background-color: #fdf1f0;   /* very light pastel pink */
                color: #8b0000;              /* soft dark red text */
                border: 1px solid #f5c6cb;
            }
            QPushButton#cancelBtn:hover {
                background-color: #fbe2e2;
            }
            QPushButton#cancelBtn:pressed {
                background-color: #f8d7da;
            }

            QPushButton#startBtn {
                background-color: #e8f5e9;   /* light green */
                color: #2e7d32;
            }
            QPushButton#startBtn:hover {
                background-color: #d0ebd1;
            }
            QPushButton#startBtn:pressed {
                background-color: #b9e0ba;
            }

            QProgressBar {
                border: 1px solid #ccc;
                border-radius: 8px;
                text-align: center;
                height: 22px;
                font-weight: bold;
                color: #333;
                background-color: #f8f9fa;
            }
            QProgressBar::chunk {
                background-color: #a5d6a7;  /* soft green */
                border-radius: 6px;
            }
        """)

        # Connections
        self.btn_input.clicked.connect(self.select_input_files)
        self.btn_output.clicked.connect(self.select_output_folder)
        self.btn_start.clicked.connect(self.start_batch)
        self.btn_cancel.clicked.connect(self.cancel_batch)

        # State
        self.input_files = []
        self.output_folder = ""
        self.current_index = 0
        self.worker = None
        self.cancel_requested = False

    def select_input_files(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "Select Videos", "", "Videos (*.mp4 *.mkv *.avi)"
        )
        if files:
            self.input_files = files
            self.input_list.clear()
            for f in files:
                self.input_list.addItem(f)

    def select_output_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Output Folder")
        if folder:
            self.output_folder = folder
            self.output_label.setText(f"Output folder: {folder}")

    def start_batch(self):
        if not self.input_files or not self.output_folder:
            show_message(self, "Please select input videos and output folder.", "Missing Info", msg_type="warning")
            return

        self.cancel_requested = False
        self.btn_start.setEnabled(False)
        self.btn_cancel.setEnabled(True)
        self.current_index = 0
        self.batch_progress.setValue(0)
        self.compress_next_file()

    def cancel_batch(self):
        self.cancel_requested = True
        if self.worker and self.worker.isRunning():
            self.worker.terminate()
            self.worker.wait()
        self.reset_ui_after_cancel()

    def reset_ui_after_cancel(self):
        self.btn_start.setEnabled(True)
        self.btn_cancel.setEnabled(False)
        self.file_progress.setValue(0)
        self.batch_progress.setValue(0)
        show_message(self, "⚠️ Compression cancelled.", "Cancelled", msg_type="warning")

    def compress_next_file(self):
        if self.cancel_requested:
            self.reset_ui_after_cancel()
            return

        if self.current_index >= len(self.input_files):
            show_message(self, "✅ All files compressed successfully!", "Done", msg_type="success")
            self.btn_start.setEnabled(True)
            self.btn_cancel.setEnabled(False)
            return

        input_file = self.input_files[self.current_index]
        base = os.path.basename(input_file)
        out_path = os.path.join(self.output_folder, f"compressed_{base}")

        settings = CompressionSettings(
            resolution=self.resolution_box.currentText(),
            crf=self.crf_box.value(),
            output_path=out_path
        )

        self.worker = FFmpegWorker(input_file, settings)
        self.worker.progress.connect(self.file_progress.setValue)
        self.worker.finished.connect(self.on_file_finished)
        self.worker.start()

    def on_file_finished(self, success: bool, message: str):
        if self.cancel_requested:
            return

        if not success:
            show_message(self, f"❌ Failed: {message}", "Error", msg_type="error")
            self.btn_start.setEnabled(True)
            self.btn_cancel.setEnabled(False)
            return

        self.file_progress.setValue(100)  # ensure it reaches 100%
        completed = self.current_index + 1
        percent = int((completed / len(self.input_files)) * 100)
        self.batch_progress.setValue(percent)

        self.current_index += 1
        self.compress_next_file()
