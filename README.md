# Encrypted Traffic Classification using k-NN

This repository contains a complete pipeline for **Website Fingerprinting**, aimed at identifying specific websites from encrypted HTTPS traffic patterns. The project was developed as part of the Network Measurement and Data Analysis Lab at **Politecnico di Milano**.

## Project Overview
The goal is to demonstrate that even with end-to-end encryption (HTTPS), network traffic leaks enough metadata (packet sizes, timing, etc.) to allow for the identification of the visited websites with significant accuracy.

## Repository Structure
- `Homework2_TrafficClassification_Emad.ipynb`: The main analysis notebook including data splitting, model training, and performance evaluation.
- `Final_Dataset.csv`: The consolidated dataset containing 20 statistical Bi-flow features extracted from raw captures.
- `images/`: Contains performance visualization charts.
- `Scripts/`:
    - `data_collection.py`: Automation script for capturing network traffic using Selenium and Scapy.
    - `feature_extraction.py`: Tool for processing PCAP files into structured CSV features.

## Methodology
1. **Data Collection**: 100 individual visits to 10 major news websites were performed locally to ensure geographic accuracy (Milan, Italy).
2. **Feature Engineering**: 20 features were extracted, including packet counts, byte volumes, and Inter-Arrival Time (IAT) statistics.
3. **Classification**: A k-Nearest Neighbors (k-NN) model was trained. Through hyperparameter tuning, the optimal $K=1$ was identified, achieving an accuracy of **33.33%**.

## Results
The model's performance was evaluated using a Confusion Matrix, revealing distinct traffic signatures for websites like *The Guardian* and *Yahoo News*.

### Performance Visualizations
<p align="center">
  <img src="images/Accuracy vs K.png" width="45%" />
  <img src="images/Confusion Matrix.png" width="45%" />
</p>

Despite the challenges of encrypted traffic, the model performed 3x better than random guessing.

## How to Use
1. Clone the repository.
2. Upload `Final_Dataset.csv` to your Google Colab or local environment.
3. Run `Homework2_TrafficClassification_Emad.ipynb` to see the full analysis and visualizations.