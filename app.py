import streamlit as st
import wfdb
import numpy as np
import matplotlib.pyplot as plt
import os
import pandas as pd
from pathlib import Path

st.write("Current Working Directory:", os.getcwd())
st.write("Data Folder Exists:", os.path.exists("data"))
st.write("Files in Data Folder:", os.listdir("data") if os.path.exists("data") else "Folder Not Found")

st.set_page_config(
    page_title="Smart ECG Signal Analyzer",
    layout="wide"
)

st.title("Smart ECG Signal Analyzer")
st.write("ECG Signal Processing and Analysis Dashbord")

# Load ECG Signal
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

record = wfdb.rdrecord(str(DATA_DIR / "100"))

ecg_signal = record.p_signal[:, 0]
fs = record.fs

time = np.arange(len(ecg_signal)) / fs

# Display Signal Information
st.subheader("ECG Signal Information")

col1, col2, col3 = st.columns(3)

col1.metric("Sampling Frequency", f"{fs} Hz")
col2.metric("Number of Samples", len(ecg_signal))
col3.metric("Duration", f"{len(ecg_signal) / fs:.2f} seconds")

# Plot Original ECG Signal
st.subheader("Original ECG Signal")

fig, ax = plt.subplots(figsize=(14, 5))

ax.plot(time[:10 * fs], ecg_signal[:10 * fs])

ax.set_title("Original ECG Signal")
ax.set_xlabel("Time (seconds)")
ax.set_ylabel("Amplitude (mV)")
ax.grid()

st.pyplot(fig)

# Audio Analysis Section

st.header("Audio Signal Analysis")

audio_folder = "audio"

audio_options = {
    "Heart Sound": "heart_sound",
    "Sample Audio": "sample_audio"
}

selected_audio = st.selectbox(
    "Choose Audio Signal",
    list(audio_options.keys())
)

audio_name = audio_options[selected_audio]

st.subheader(f"{selected_audio} Playback")

# Original Audio
original_path = os.path.join(
    audio_folder,
    f"{audio_name}.wav"
)

if os.path.exists(original_path):
    st.write("Original Audio")
    st.audio(original_path)
else:
    st.warning("Original audio file was not found.")

# Noisy Audio
noisy_path = os.path.join(
    audio_folder,
    f"{audio_name}_noisy.wav"
)

if os.path.exists(noisy_path):
    st.write("Noisy Audio")
    st.audio(noisy_path)

# Filtered Audio
filtered_path = os.path.join(
    audio_folder,
    f"{audio_name}_filtered.wav"
)

if os.path.exists(filtered_path):
    st.write("Filtered Audio")
    st.audio(filtered_path)