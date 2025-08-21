from dataclasses import dataclass

@dataclass
class CompressionSettings:
    resolution: str   # "Original", "1080p", "720p", "480p"
    crf: int          # Constant Rate Factor (15–40 typical)
    output_path: str  # Full path for compressed video
