import wfdb
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt
from scipy.signal import find_peaks
import pandas as pd
import os
import urllib.request
from scipy.io import wavfile
import winsound

# Create audio folder automatically
os.makedirs("audio", exist_ok=True)

# Download a real heart sound recording 
heart_sound_path = "audio/heart_sound.wav"

heart_sound_url = (
    "https://physionet.org/files/challenge-2016/1.0.0/"
    "training-a/a0001.wav"
)

try:
    if not os.path.exists(heart_sound_path):
        urllib.request.urlretrieve(heart_sound_url, heart_sound_path)
        
    print("Heart Sound Download Successfully!")
    
except Exception as e:
    print("Heart sound download failed:", e)
    

# Generate an ordinary audio signal
sample_rate = 44100
duration = 4

t = np.linspace(0, duration, sample_rate * duration, endpoint=False)

audio_signal = (
    0.5 * np.sin(2 * np.pi * 440 * t)
    + 0.3 * np.sin(2 * np.pi * 554.37 * t)
    + 0.2 * np.sin(2 * np.pi * 659.25 * t)
)

audio_signal = audio_signal / np.max(np.abs(audio_signal))

audio_signal = (audio_signal * 32767).astype(np.int16)

wavfile.write(
    "audio/sample_audio.wav",
    sample_rate,
    audio_signal
)

print("Sample Audio Created Successfully!")
print("Audio Files Are Saved In The Audio Folder.")

# Play original heart sound
heart_sound_path = "audio/heart_sound.wav"

if os.path.exists(heart_sound_path):
    print("\nPlaying Original Heart Sound...")
    winsound.PlaySound(
        heart_sound_path,
        winsound.SND_FILENAME
    )
else:
    print("Heart Sound File Was Not Downloaded.")
    
# Play generated sample audio
print("\nPlaying Sample Audio...")

winsound.PlaySound(
    "audio/sample_audio.wav",
    winsound.SND_FILENAME
)

print("\nAudio playback finished!")

# Audio Noise and Filtering

def process_audio(file_path, output_name, cutoff):

    sample_rate, audio = wavfile.read(file_path)

    # Convert stereo audio to mono
    if audio.ndim == 2:
        audio = audio.mean(axis=1)

    # Normalize audio
    audio = audio.astype(np.float64)

    if np.issubdtype(wavfile.read(file_path)[1].dtype, np.integer):
        audio = audio / 32768.0

    # Add Gaussian Noise
    noise = np.random.normal(0, 0.03, len(audio))
    noisy_audio = audio + noise

    # Apply Butterworth Low Pass Filter
    b, a = butter(
        4,
        cutoff,
        btype="low",
        fs=sample_rate
    )

    filtered_audio = filtfilt(b, a, noisy_audio)

    # Save audio files
    noisy_output = np.clip(noisy_audio, -1, 1)
    filtered_output = np.clip(filtered_audio, -1, 1)

    wavfile.write(
        f"audio/{output_name}_noisy.wav",
        sample_rate,
        (noisy_output * 32767).astype(np.int16)
    )

    wavfile.write(
        f"audio/{output_name}_filtered.wav",
        sample_rate,
        (filtered_output * 32767).astype(np.int16)
    )

    print(f"\n{output_name} Processing Completed!")

    # Play Noisy Audio
    print("Playing Noisy Audio...")
    winsound.PlaySound(
        f"audio/{output_name}_noisy.wav",
        winsound.SND_FILENAME
    )

    # Play Filtered Audio
    print("Playing Filtered Audio...")
    winsound.PlaySound(
        f"audio/{output_name}_filtered.wav",
        winsound.SND_FILENAME
    )
    
        # Calculate Quality Metrics

    mse_noisy = np.mean((audio - noisy_audio) ** 2)
    rmse_noisy = np.sqrt(mse_noisy)

    mse_filtered = np.mean((audio - filtered_audio) ** 2)
    rmse_filtered = np.sqrt(mse_filtered)

    noise_power = np.mean((audio - noisy_audio) ** 2)
    filtered_noise_power = np.mean((audio - filtered_audio) ** 2)

    signal_power = np.mean(audio ** 2)

    snr_noisy = 10 * np.log10(
        signal_power / (noise_power + 1e-12)
    )

    snr_filtered = 10 * np.log10(
        signal_power / (filtered_noise_power + 1e-12)
    )

    print("\nAudio Quality Metrics")
    print("----------------------------")
    print("MSE Noisy:", mse_noisy)
    print("RMSE Noisy:", rmse_noisy)
    print("SNR Noisy:", snr_noisy, "dB")

    print("MSE Filtered:", mse_filtered)
    print("RMSE Filtered:", rmse_filtered)
    print("SNR Filtered:", snr_filtered, "dB")

    # Plot Time Domain Signals

    samples_to_plot = min(3 * sample_rate, len(audio))
    time_axis = np.arange(samples_to_plot) / sample_rate

    plt.figure(figsize=(14, 8))

    plt.subplot(3, 1, 1)
    plt.plot(time_axis, audio[:samples_to_plot])
    plt.title(f"{output_name} - Original Audio")
    plt.grid()

    plt.subplot(3, 1, 2)
    plt.plot(time_axis, noisy_audio[:samples_to_plot])
    plt.title(f"{output_name} - Noisy Audio")
    plt.grid()

    plt.subplot(3, 1, 3)
    plt.plot(time_axis, filtered_audio[:samples_to_plot])
    plt.title(f"{output_name} - Filtered Audio")
    plt.xlabel("Time (seconds)")
    plt.grid()

    plt.tight_layout()
    
    plt.savefig(
        f"audio/{output_name}_time_analysis.png",
        dpi=300,
        bbox_inches="tight"
    )
    
    plt.show()
    plt.close()

    # FFT Analysis

    original_fft = np.fft.rfft(audio)
    noisy_fft = np.fft.rfft(noisy_audio)
    filtered_fft = np.fft.rfft(filtered_audio)

    frequencies = np.fft.rfftfreq(
        len(audio),
        1 / sample_rate
    )

    plt.figure(figsize=(14, 5))

    plt.plot(frequencies, np.abs(original_fft), label="Original")
    plt.plot(frequencies, np.abs(noisy_fft), label="Noisy")
    plt.plot(frequencies, np.abs(filtered_fft), label="Filtered")

    plt.title(f"{output_name} - Frequency Spectrum")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.xlim(0, min(2000, sample_rate / 2))
    plt.legend()
    plt.grid()
    plt.savefig(
    f"audio/{output_name}_frequency_analysis.png",
    dpi=300,
    bbox_inches="tight"
    )   

    plt.show()
    plt.close()
    
        # Save Analysis Report

    results = {
        "Metric": [
            "MSE",
            "RMSE",
            "SNR (dB)"
        ],
        "Noisy Audio": [
            mse_noisy,
            rmse_noisy,
            snr_noisy
        ],
        "Filtered Audio": [
            mse_filtered,
            rmse_filtered,
            snr_filtered
        ]
    }

    report_df = pd.DataFrame(results)

    report_path = f"audio/{output_name}_report.csv"

    report_df.to_csv(report_path, index=False)

    print("\nAnalysis Report Saved:", report_path)


# Process Heart Sound
if os.path.exists("audio/heart_sound.wav"):
    process_audio(
        "audio/heart_sound.wav",
        "heart_sound",
        400
    )

# Process Sample Audio
process_audio(
    "audio/sample_audio.wav",
    "sample_audio",
    1000
)

# Load ECG signal
record = wfdb.rdrecord('data/100')

ecg_signal = record.p_signal[:, 0]
fs = record.fs

# Create time axis
time = np.arange(len(ecg_signal)) / fs

# Add Gaussian Noise 
noise_level = 0.1

noise = np.random.normal(
    0,
    noise_level,
    len(ecg_signal)
)

noisy_ecg = ecg_signal + noise

# Plot Original and Noisy ECG
plt.figure(figsize=(14, 6))

plt.subplot(2, 1, 1)
plt.plot(time[:10 * fs], ecg_signal[:10 * fs])
plt.title("Original ECG Signal")
plt.xlabel("Time(Seconds)")
plt.ylabel("Amplitude (mV)")
plt.grid()

plt.subplot(2, 1, 2)
plt.plot(time[:10 * fs], noisy_ecg[:10 * fs])
plt.title("ECG Signal with Gaussian Noise")
plt.xlabel("Time (Seconds)")
plt.ylabel("Amplitude (mV)")
plt.grid()

plt.tight_layout()
plt.show()

# Calculate Signal Quality Metrics

mse = np.mean((ecg_signal - noisy_ecg) ** 2)

rmse = np.sqrt(mse)

signal_power = np.mean(ecg_signal ** 2)
noise_power = np.mean((ecg_signal - noisy_ecg) ** 2)

snr = 10 * np.log10(signal_power / noise_power)

print("\nSignal Quality Metrics")
print("----------------------")
print("MSE:", mse)
print("RMSE:", rmse)
print("SNR:", snr, "dB")

# Design Low-Pass butterworth Filter
cutoff_frequency = 40
filter_order = 4

b, a = butter(
    filter_order,
    cutoff_frequency,
    btype='low',
    fs=fs
)

# Apply Filter
filtered_ecg = filtfilt(b, a, noisy_ecg)

# Plot Filtered Signal 
plt.figure(figsize=(14, 6))

plt.subplot(2, 1, 1)
plt.plot(time[:10 * fs], noisy_ecg[:10 * fs])
plt.title("Noisy ECG Signal")
plt.xlabel("Time (Seconds)")
plt.ylabel("Amplitude (mV)")
plt.grid()

plt.subplot(2, 1, 2)
plt.plot(time[:10 * fs], filtered_ecg[:10 * fs])
plt.title("Filtered ECG Signal")
plt.xlabel("Time(Seconds)")
plt.ylabel("Amplitude(mV)")
plt.grid()

plt.tight_layout()
plt.show()

# Calculate Filtered Signal Metrics

filtered_mse = np.mean((ecg_signal - filtered_ecg) ** 2)

filtered_rmse = np.sqrt(filtered_mse)

filtered_noise_power = np.mean((ecg_signal - filtered_ecg) ** 2)

filtered_snr = 10 * np.log10(
    signal_power / filtered_noise_power
)

# Compare Signal Quality

print("\nSignal Quality Comparison")
print("--------------------------------")

print("Original Noisy Signal:")
print("MSE:", mse)
print("RMSE:", rmse)
print("SNR:", snr, "dB")

print("\nFiltered Signal:")
print("MSE:", filtered_mse)
print("RMSE:", filtered_rmse)
print("SNR:", filtered_snr, "dB")

# Frequency Domain Analysis using FFT

fft_signal = np.fft.rfft(ecg_signal)
fft_noisy = np.fft.rfft(noisy_ecg)
fft_filtered = np.fft.rfft(filtered_ecg)

frequancies = np.fft.rfftfreq(len(ecg_signal), 1 / fs)

# Feature Extraction
def extract_features(signal):
    features = {}
    
    features["Mean"] = np.mean(signal)
    features["Variance"] = np.var(signal)
    features["RMS"] = np.sqrt(np.mean(signal ** 2))
    features["Energy"] = np.sum(signal ** 2)
    
    zero_crossings = np.where(np.diff(np.sign(signal)))[0]
    features["Zero Crossings Rate"] = len(zero_crossings) / len(signal)
    
    features["Peak Amplitude"] = np.max(np.abs(signal))
    
    return features

# Extract Features from ECG Signals

original_features = extract_features(ecg_signal)
noisy_features = extract_features(noisy_ecg)
filtered_features = extract_features(filtered_ecg)

# Detect R Peaks

r_peaks, _ = find_peaks(
    filtered_ecg,
    distance=int(0.6 * fs),
    prominence=0.5
)

# Calculate RR Intervals

rr_intervals = np.diff(r_peaks) / fs

# Calculate Heart Rate

if len(rr_intervals) > 0:
    heart_rate = 60 / np.mean(rr_intervals)
else:
    heart_rate = 0
    
# Display Results

print("\nECG Analysis")
print("--------------------------------")
print("Detected R Peaks:", len(r_peaks))
print("Average RR Interval:", np.mean(rr_intervals) if len(rr_intervals) > 0 else 0, "seconds")
print("Estimated Heart Rate:", heart_rate, "BPM")



# Display Features

print("\nECG Signal Features")
print("--------------------------------")

print("\nOriginal ECG:")
for feature, value in original_features.items():
    print(f"{feature}: {value:.4f}")
    
print("\nNoisy ECG:")
for feature, value in noisy_features.items():
    print(f"{feature}: {value:.4f}")
    
print("\nFiltered ECG:")
for feature, value in filtered_features.items():
    print(f"{feature}: {value:.4f}")

# Calculate Magnitude Spectrum
magnitude_original = np.abs(fft_signal)
magnitude_noisy = np.abs(fft_noisy)
magnitude_filtered = np.abs(fft_filtered)

# Plot Frequency Spectrum
plt.figure(figsize=(14, 6))

plt.plot(frequancies, magnitude_original, label="Original ECG")
plt.plot(frequancies, magnitude_noisy, label="Noisy ECG", alpha=0.7)
plt.plot(frequancies, magnitude_filtered, label="Filtered ECG", alpha=0.7)

plt.title("ECG Frequency Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.xlim(0, 100)

plt.legend()
plt.grid()
plt.tight_layout()

plt.show()


# Display signal information
print("ECG Signal Loaded Successfully!")
print("Sampling Frequency:", fs, "Hz")
print("Number of Samples:", len(ecg_signal))
print("Signal Duration:", len(ecg_signal) / fs, "seconds")

# Plot ECG Signal
plt.figure(figsize=(14, 5))
plt.plot(time[:10 * fs], ecg_signal[:10 * fs])

plt.title("ECG Signal - First 10 Seconds")
plt.xlabel("Time (Seconds)")
plt.ylabel("Amplitude (mV)")
plt.grid()

plt.show()

# Create Features DataFrame

features_df = pd.DataFrame({
    "Original ECG": original_features,
    "Noisy ECG": noisy_features,
    "Filtered ECG": filtered_features
})

print("\nECG Features Table")
print(features_df.round(4))

process_audio(
    "audio/sample_audio.wav",
    "sample_audio",
    1000
)

# Create Combined Excel Report

heart_report = pd.read_csv("audio/heart_sound_report.csv")
sample_report = pd.read_csv("audio/sample_audio_report.csv")

with pd.ExcelWriter("audio/Audio_Analysis_Report.xlsx") as writer:

    heart_report.to_excel(
        writer,
        sheet_name="Heart Sound",
        index=False
    )

    sample_report.to_excel(
        writer,
        sheet_name="Sample Audio",
        index=False
    )

print("\nExcel Report Created Successfully!")
print("Saved at: audio/Audio_Analysis_Report.xlsx")