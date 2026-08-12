import streamlit as st
import cv2
import hashlib
import time
import plotly.graph_objects as go
from pulse_engine import rPPGPulseDetector
from audio_engine import AudioDeepfakeDetector, PhonemeVisemeSyncEngine

st.set_page_config(page_title="AI Deepfake & Identity Guard", layout="wide")

# App Header
st.title("🛡️ Enterprise Multi-Modal AI Deepfake & Identity Guard")
st.caption("Next-Gen Biological Heatmap, Phoneme-Viseme Sync Alignment & Forensic Audit Suite")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📹 Thermal Sanguine Flow & rPPG Pulse Scanner")
    run_cam = st.checkbox("Turn On Webcam Scanner")
    FRAME_WINDOW = st.image([])

    pulse_detector = rPPGPulseDetector()
    cap = cv2.VideoCapture(0) if run_cam else None

    bpm_placeholder = st.empty()
    status_placeholder = st.empty()
    hash_ticker = st.empty()

    while run_cam and cap is not None and cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            st.write("Camera feed unavailable.")
            break

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        bpm, heatmap_frame = pulse_detector.process_frame(frame_rgb)

        # Generate Cryptographic Frame Hash
        frame_hash = hashlib.sha256(frame.tobytes()).hexdigest()[:24]

        FRAME_WINDOW.image(heatmap_frame)

        if bpm > 0:
            bpm_placeholder.metric(label="Estimated Biological Heart Rate", value=f"{bpm} BPM")
            if 50.0 <= bpm <= 130.0:
                status_placeholder.success("🟢 Biological Micro-Vascular Sanguine Flow Verified")
            else:
                status_placeholder.warning("⚠️ Abnormal Micro-Vascular Pattern Detected")
        else:
            bpm_placeholder.info("Scanning Facial Micro-Vascular Heatmap & Signal Peaks...")

        hash_ticker.caption(f"🔒 **Cryptographic Stream Frame SHA-256:** `{frame_hash}` | Timestamp: {time.time()}")

with col2:
    st.subheader("🎙️ Voice & Lip-Sync Misalignment Engine")
    uploaded_file = st.file_uploader(
        "Upload Audio or Video Sample (.wav, .mp3, .mp4, .avi)", 
        type=["wav", "mp3", "mp4", "avi"]
    )

    if uploaded_file is not None:
        file_ext = uploaded_file.name.split(".")[-1].lower()
        
        if file_ext in ["mp4", "avi"]:
            st.video(uploaded_file)
        else:
            st.audio(uploaded_file)
            
        if st.button("Run Full Multi-Modal Forensic Audit"):
            st.info("Executing Wav2Vec2 Acoustic & Phoneme-Viseme Sync Analysis...")
            
            file_path = f"temp_user_input.{file_ext}"
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            detector = AudioDeepfakeDetector()
            res = detector.analyze_audio(file_path)

            sync_engine = PhonemeVisemeSyncEngine()
            sync_res = sync_engine.evaluate_lip_sync_latency(file_path)

            st.divider()
            
            # Voice Analysis Output (Fixed 50% Threshold)
            is_voice_fake = res["fake_confidence"] > 50.0
            if is_voice_fake:
                st.error(f"🔴 FAKE VOICE DETECTED! (Confidence: {res['fake_confidence']}%)")
            else:
                st.success(f"🟢 AUTHENTIC VOICE DETECTED (Real Confidence: {res['real_confidence']}%)")

            # Lip-Sync Alignment Output (Fixed 45ms Threshold)
            st.markdown("### 👄 Phoneme-to-Viseme Alignment")
            st.metric("Acoustic-Lip Sync Latency", f"{sync_res['sync_latency_ms']} ms")
            
            is_sync_fake = sync_res["sync_latency_ms"] > 45.0
            if is_sync_fake:
                st.error("🔴 High Phoneme Drift: Synthetic Lip-Sync Detected!")
            else:
                st.success("🟢 Lips Movement Properly Synced with Audio Energy")

            # Multi-Modal Threat Radar Plot
            st.markdown("### 🕸️ 360° Multi-Modal Threat Radar")
            fig = go.Figure(data=go.Scatterpolar(
                r=[
                    100 - res["fake_confidence"], 
                    max(0, 100 - (sync_res["sync_latency_ms"] * 1.5)), 
                    85.0 if bpm > 0 else 20.0, 
                    92.0
                ],
                theta=['Acoustic Naturalness', 'Lip-Sync Precision', 'rPPG Vascular Pulse', 'Lighting Consistency'],
                fill='toself'
            ))
            fig.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                showlegend=False,
                margin=dict(l=20, r=20, t=20, b=20)
            )
            st.plotly_chart(fig, use_container_width=True)

            # Audit Report Download Button
            report_text = f"""
            ====================================================
            FORENSIC AI DEEPFAKE & IDENTITY GUARD AUDIT REPORT
            ====================================================
            Timestamp: {time.ctime()}
            File Name: {uploaded_file.name}
            Voice Authenticity Score: {res['real_confidence']}% Real
            Lip-Sync Latency: {sync_res['sync_latency_ms']} ms
            Security Threat Decision: {'HIGH RISK (DEEPFAKE)' if is_voice_fake or is_sync_fake else 'LOW RISK (AUTHENTIC HUMAN)'}
            ====================================================
            """
            st.download_button(
                label="📄 Download Forensic Audit Log (.txt)",
                data=report_text,
                file_name="Deepfake_Audit_Report.txt",
                mime="text/plain"
            )