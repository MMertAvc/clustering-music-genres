# Clustering Music Genres — K-Means Unsupervised Learning

An unsupervised machine learning project that clusters Spotify tracks into music genre groups based on audio features using K-Means, with a Streamlit web application for cluster prediction.

---

## English

### About

This project applies K-Means clustering to the Spotify 2000 dataset to discover natural groupings of songs based on audio characteristics such as tempo, energy, danceability, loudness, and valence. Feature scaling and label encoding are applied before clustering. The trained K-Means model and preprocessing artifacts are served through a Streamlit app.

### Features

- Unsupervised K-Means clustering on Spotify audio features
- Input features: BPM, Energy, Danceability, Loudness, Liveness, Valence, Length, Acousticness, Speechiness, Popularity
- Saved models: `kmeans_model.joblib`, `scaler.joblib`, `label_encoders.joblib`
- Streamlit web app for track cluster assignment

### Dataset

**Source:** [Kaggle — Spotify 2000](https://www.kaggle.com/datasets/iamsumat/spotify-top-2000s-mega-dataset)

| File | Size | Status |
|---|---|---|
| `Spotify-2000.csv` | 160 KB | ✅ Included |

2,000 Spotify tracks with 15 audio and metadata features.

### Model Architecture / Tech Stack

```
Spotify Audio Features (10 features)
→ Label Encoding + Standard Scaling
→ K-Means Clustering (k via Elbow Method)
→ Genre Cluster Assignment
```

**Tech Stack:** Python · scikit-learn · pandas · NumPy · matplotlib · joblib · Streamlit

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Requirements

```
numpy
pandas
scikit-learn
matplotlib
seaborn
streamlit
joblib
```

---

## Türkçe

### Hakkında

Bu proje, tempo, enerji, dans edilebilirlik, ses şiddeti ve valans gibi ses özelliklerine dayalı olarak şarkıların doğal gruplamalarını keşfetmek için Spotify 2000 veri setine K-Means kümeleme uygular. Kümeleme öncesinde özellik ölçeklendirme ve etiket kodlama uygulanır.

### Özellikler

- Spotify ses özelliklerinde gözetimsiz K-Means kümeleme
- Giriş özellikleri: BPM, Enerji, Dans Edilebilirlik, Ses Şiddeti, Canlılık, Valans, Uzunluk, Akustiklik, Konuşma, Popülerlik
- Kaydedilen modeller: `kmeans_model.joblib`, `scaler.joblib`, `label_encoders.joblib`
- Parça kümesi ataması için Streamlit web uygulaması

### Veri Seti

**Kaynak:** [Kaggle — Spotify 2000](https://www.kaggle.com/datasets/iamsumat/spotify-top-2000s-mega-dataset)

| Dosya | Boyut | Durum |
|---|---|---|
| `Spotify-2000.csv` | 160 KB | ✅ Dahil |

15 ses ve meta veri özelliğiyle 2.000 Spotify parçası.

### Model Mimarisi / Teknoloji Yığını

```
Spotify Ses Özellikleri (10 özellik)
→ Etiket Kodlama + Standart Ölçeklendirme
→ K-Means Kümeleme (k, Dirsek Yöntemi ile belirlenir)
→ Tür Kümesi Ataması
```

**Teknoloji Yığını:** Python · scikit-learn · pandas · NumPy · matplotlib · joblib · Streamlit

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Gereksinimler

```
numpy
pandas
scikit-learn
matplotlib
seaborn
streamlit
joblib
```
