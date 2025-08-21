from PySide6.QtCore import QThread, Signal
from .ffmpeg_utils import build_ffmpeg_command, run_ffmpeg, get_video_duration
from .progress_parser import parse_progress

class FFmpegWorker(QThread):
    progress = Signal(int)   # progress percentage
    finished = Signal(bool, str)

    def __init__(self, input_file, settings):
        super().__init__()
        self.input_file = input_file
        self.settings = settings
        self.duration = get_video_duration(input_file)

    def run(self):
        cmd = build_ffmpeg_command(self.input_file, self.settings)

        def on_progress(line):
            seconds = parse_progress(line)
            if seconds and self.duration > 0:
                percent = int((seconds / self.duration) * 100)
                self.progress.emit(min(percent, 100))

        success = run_ffmpeg(cmd, on_progress)
        if success:
            self.finished.emit(True, self.settings.output_path)
        else:
            self.finished.emit(False, "Compression failed")
