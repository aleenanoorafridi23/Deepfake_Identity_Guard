# 🛡️ Enterprise Multi-Modal AI Deepfake & Digital Identity Guard

An enterprise-grade, multi-modal biometric authentication and synthetic media defense platform. This prototype combines real-time biological signal extraction (rPPG), acoustic spectral analysis, and phoneme-to-viseme temporal alignment to detect deepfake video streams, synthetic audio, and digital identity spoofing.

---

## 🌟 Key Architecture & Multi-Modal Engines

* **📹 Biological Heatmap & rPPG Pulse Scanner:**
  * Uses remote Photoplethysmography (rPPG) via green channel (G) light absorbance variations.
  * Generates real-time micro-vascular blood flow thermal heatmaps over facial Regions of Interest (ROI).
  * Estimates biological Heart Rate (BPM) to verify human pulse signatures against static or synthetic avatars.

* **🎙️ Acoustic Spectral Deepfake Detection:**
  * Leverages spectral flatness and Zero-Crossing Rates (ZCR) via acoustic feature extraction.
  * Identifies frequency distribution anomalies and robotic synthesis artifacts common in AI voice clones.

* **👄 Phoneme-to-Viseme Sync Alignment Engine:**
  * Measures temporal latency between acoustic energy spikes (phonemes) and lip movement dynamics (visemes).
  * Flags synthetic lip-sync generation when acoustic-visual drift exceeds enterprise thresholds (> 45 ms).

* **🕸️ 360° Forensic Threat Radar & Cryptographic Verification:**
  * Computes dynamic risk metrics across acoustic naturalness, lip precision, vascular pulse, and lighting consistency.
  * Generates real-time per-frame SHA-256 cryptographic hashes to prevent stream injection attacks.

---

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Frontend / Dashboard:** Streamlit, Plotly
* **Computer Vision & Signal Processing:** OpenCV, SciPy, NumPy
* **Audio Analytics:** Librosa, FFmpeg
* **Security & Cryptography:** SHA-256 Frame Hashing
*
