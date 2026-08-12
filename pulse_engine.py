import cv2
import numpy as np
from scipy.signal import find_peaks

class rPPGPulseDetector:
    def __init__(self):
        self.green_values = []
        self.fps = 30  # Standard webcam FPS

    def generate_sanguine_heatmap(self, frame_rgb, roi_box):
        """Generates a real-time micro-vascular blood flow heatmap overlay on face."""
        ymin, ymax, xmin, xmax = roi_box
        roi = frame_rgb[ymin:ymax, xmin:xmax]
        
        if roi.size == 0:
            return frame_rgb

        # Extract green channel intensity & amplify micro-variations
        green_ch = roi[:, :, 1].astype(np.float32)
        amplified = cv2.normalize(green_ch, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX)
        heatmap = cv2.applyColorMap(amplified.astype(np.uint8), cv2.COLORMAP_JET)
        heatmap_rgb = cv2.cvtColor(heatmap, cv2.COLOR_BGR2RGB)

        # Blend original frame with sanguine thermal heatmap
        overlay_frame = frame_rgb.copy()
        overlay_frame[ymin:ymax, xmin:xmax] = cv2.addWeighted(
            roi, 0.45, heatmap_rgb, 0.55, 0
        )
        return overlay_frame

    def process_frame(self, frame_rgb):
        if frame_rgb is None or frame_rgb.size == 0:
            return 0.0, frame_rgb

        h, w, _ = frame_rgb.shape
        # Define facial/forehead ROI
        ymin, ymax = int(h * 0.15), int(h * 0.40)
        xmin, xmax = int(w * 0.35), int(w * 0.65)
        
        roi = frame_rgb[ymin:ymax, xmin:xmax]
        if roi.size == 0:
            return 0.0, frame_rgb

        # Generate live thermal sanguine heatmap overlay
        processed_frame = self.generate_sanguine_heatmap(frame_rgb, (ymin, ymax, xmin, xmax))

        # Extract average green intensity for rPPG calculation
        mean_green = np.mean(roi[:, :, 1])
        self.green_values.append(mean_green)

        if len(self.green_values) > 150:
            self.green_values.pop(0)

        bpm = self.calculate_bpm()
        return bpm, processed_frame

    def calculate_bpm(self):
        if len(self.green_values) < 60:
            return 0.0

        signal = np.array(self.green_values)
        normalized_signal = (signal - np.mean(signal)) / (np.std(signal) + 1e-6)

        peaks, _ = find_peaks(normalized_signal, distance=self.fps / 2.5)

        if len(peaks) > 1:
            peak_intervals = np.diff(peaks) / self.fps
            mean_interval = np.mean(peak_intervals)
            bpm = 60.0 / mean_interval if mean_interval > 0 else 0.0
            return round(bpm, 1)

        return 0.0