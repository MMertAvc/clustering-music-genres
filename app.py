import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Load the model
try:
    kmeans = joblib.load('kmeans_model.joblib')
except FileNotFoundError:
    st.error("❌ K-Means model file not found. Please ensure 'kmeans_model.joblib' is in the same folder.")
    st.stop()

# Load the scaler
try:
    scaler = joblib.load('scaler.joblib')
except FileNotFoundError:
    st.error("❌ Scaler file not found. Please ensure 'scaler.joblib' is in the same folder.")
    st.stop()

# Page title
st.set_page_config(page_title="🎵 Music Genre Clustering", layout="centered")
st.title("🎧 Music Genre Clustering")
st.write("Enter the audio features of a song and see which cluster (genre style) it belongs to.")

# Sidebar input features
st.sidebar.header("🎚️ Input Audio Features")
bpm = st.sidebar.number_input("Beats Per Minute (BPM)", min_value=0, max_value=300, value=120)
loudness = st.sidebar.number_input("Loudness (dB)", min_value=-60, max_value=0, value=-10)
liveness = st.sidebar.number_input("Liveness", min_value=0.0, max_value=1.0, value=0.1)
valence = st.sidebar.number_input("Valence", min_value=0.0, max_value=1.0, value=0.5)
acousticness = st.sidebar.number_input("Acousticness", min_value=0.0, max_value=1.0, value=0.2)
speechiness = st.sidebar.number_input("Speechiness", min_value=0.0, max_value=1.0, value=0.1)

# Optional: Add human-readable labels for clusters
cluster_labels = {
    0: "Energetic & Modern 🎶",
    1: "Calm & Acoustic 🌿",
    2: "Dance & Party 💃",
    3: "Experimental & Ambient 🎧",
    4: "Lyrical & Talky 🎤"
}

# Predict button
if st.button("Predict Music Cluster"):
    input_data = np.array([[bpm, loudness, liveness, valence, acousticness, speechiness]])
    input_scaled = scaler.transform(input_data)
    cluster = kmeans.predict(input_scaled)[0]

    label = cluster_labels.get(cluster, f"Cluster {cluster}")
    st.success(f"🎵 This song belongs to: **{label}**")
