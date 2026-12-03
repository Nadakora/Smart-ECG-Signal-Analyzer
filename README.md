# Smart ECG Signal Analyzer ❤️

### ECG & Audio Signal Processing and Analysis using Python

## 📌 Project Overview

Smart ECG Signal Analyzer is a biomedical signal processing project developed using Python.

The project focuses on analyzing Electrocardiogram (ECG) signals and audio signals, applying different Digital Signal Processing (DSP) techniques to reduce noise, improve signal quality, extract useful features, and visualize signal characteristics.

The system provides an interactive dashboard using Streamlit to make signal analysis easier and more accessible.

## 🎯 Project Objectives

- Analyze real ECG signals.
- Process heart sound recordings and ordinary audio signals.
- Add Gaussian noise to study its effect on signals.
- Apply Butterworth Low-Pass Filtering to reduce unwanted noise.
- Compare original, noisy, and filtered signals.
- Analyze signals in both time and frequency domains.
- Extract important statistical features.
- Evaluate signal quality using MSE, RMSE, and SNR.
- Visualize and save analysis results.

## 🚀 Main Features

### 1. ECG Signal Analysis

- Load ECG recordings from the MIT-BIH Arrhythmia Database.
- Display ECG signals in the time domain.
- Add artificial Gaussian noise.
- Apply Butterworth filtering.
- Detect R-peaks.
- Estimate heart rate (BPM).
- Calculate RR intervals.
- Extract statistical features.

### 2. Heart Sound Analysis

- Load real heart sound recordings.
- Play original heart sound recordings.
- Add Gaussian noise.
- Apply Butterworth Low-Pass Filtering.
- Compare original, noisy, and filtered recordings.
- Analyze frequency components using FFT.

### 3. Audio Signal Processing

- Generate a sample audio signal.
- Play original and processed audio.
- Add artificial noise.
- Apply digital filtering.
- Compare signal quality before and after processing.

### 4. Signal Quality Evaluation

The project uses three important evaluation metrics:

| Metric | Description |
|---|---|
| MSE | Mean Squared Error |
| RMSE | Root Mean Squared Error |
| SNR | Signal-to-Noise Ratio |

### 5. Frequency Domain Analysis

Fast Fourier Transform (FFT) is used to analyze the frequency components of the signals.

### 6. Data Visualization and Reports

- Time-domain signal plots.
- Frequency spectrum plots.
- Original vs. Noisy vs. Filtered comparisons.
- CSV analysis reports.
- Excel combined report.
- PNG figures saved automatically.

## 🛠️ Technologies Used

- Python
- NumPy
- SciPy
- Pandas
- Matplotlib
- WFDB
- Streamlit
- FFT
- Butterworth Filter

## 📂 Project Structure


Smart ECG Signal Analyzer/
│
├── data/
│   ├── 100.dat
│   ├── 100.hea
│   └── 100.atr
│
└── Smart_ECG_Signal_Analyzer/
    │
    ├── main.py
    ├── app.py
    │
    └── audio/
        ├── heart_sound.wav
        ├── heart_sound_noisy.wav
        ├── heart_sound_filtered.wav
        │
        ├── sample_audio.wav
        ├── sample_audio_noisy.wav
        ├── sample_audio_filtered.wav
        │
        ├── Audio_Analysis_Report.xlsx
        │
        └── Analysis Plots and CSV Reports


## ⚙️ Installation

### 1. Clone the Repository





### 2. Navigate to the Project Folder


cd Smart-ECG-Signal-Analyzer/Smart_ECG_Signal_Analyzer


### 3. Install Required Libraries


pip install numpy scipy pandas matplotlib wfdb streamlit openpyxl


### 4. Run the Main Analysis


python main.py


### 5. Run the Streamlit Dashboard


streamlit run app.py


## 📊 Signal Processing Workflow

The project follows these main processing steps:

1. Load the original signal.
2. Display the signal in the time domain.
3. Add Gaussian noise.
4. Apply Butterworth Low-Pass Filtering.
5. Compare the original, noisy, and filtered signals.
6. Perform FFT analysis.
7. Extract statistical features.
8. Calculate signal quality metrics.
9. Save plots and reports.

## 🧠 Applications

- Biomedical Signal Processing.
- ECG Signal Analysis.
- Heart Sound Analysis.
- Digital Signal Processing (DSP).
- Noise Reduction.
- Biomedical Data Visualization.

## ⚠️ Disclaimer

This project is developed for educational and academic purposes only.

The ECG and heart sound analysis results are not intended for medical diagnosis or clinical decision-making.

## 👩‍💻 Project Information
**Author:** Nada Mostafa El-Sayed Mostafa

**Project Name:** Smart ECG Signal Analyzer

**Field:** Artificial Intelligence / Biomedical Signal Processing

**Programming Language:** Python

**University Project:** Faculty of Artificial Intelligence

---
