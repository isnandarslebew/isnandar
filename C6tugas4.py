"""
==========================================================
 TUGAS 4 - Klasifikasi Kelayakan Mahasiswa
 Chapter 6: Machine Learning & AI
==========================================================
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# ==========================================================
# 1. Membuat Dataset Mahasiswa
# ==========================================================
def buat_dataset(seed=42):
    np.random.seed(seed)

    n = 200

    data = {
        "IPK": np.round(np.random.uniform(2.0, 4.0, n), 2),
        "Semester": np.random.randint(2, 9, n),
        "Penghasilan_Ortu": np.random.randint(1_000_000, 10_000_000, n),
        "Jumlah_Tanggungan": np.random.randint(1, 6, n),
    }

    df = pd.DataFrame(data)

    # Aturan kelayakan (logika sederhana)
    df["Layak"] = np.where(
        (df["IPK"] >= 3.2) &
        (df["Penghasilan_Ortu"] <= 5_000_000),
        1, 0
    )

    return df


# ==========================================================
# 2. Preprocessing
# ==========================================================
def preprocessing(df):
    X = df.drop("Layak", axis=1)
    y = df["Layak"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    return X_train, X_test, y_train, y_test, X_train_scaled, X_test_scaled, scaler


# ==========================================================
# 3. Training Model
# ==========================================================
def train_model(X_train, X_test, y_train, y_test,
                X_train_scaled, X_test_scaled):

    results = {}

    # KNN
    knn = KNeighborsClassifier(n_neighbors=5)
    knn.fit(X_train_scaled, y_train)
    y_pred_knn = knn.predict(X_test_scaled)
    acc_knn = accuracy_score(y_test, y_pred_knn)
    results["KNN"] = acc_knn

    # Decision Tree
    dt = DecisionTreeClassifier(max_depth=5, random_state=42)
    dt.fit(X_train, y_train)
    y_pred_dt = dt.predict(X_test)
    acc_dt = accuracy_score(y_test, y_pred_dt)
    results["Decision Tree"] = acc_dt

    # Random Forest
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    y_pred_rf = rf.predict(X_test)
    acc_rf = accuracy_score(y_test, y_pred_rf)
    results["Random Forest"] = acc_rf

    print("\n=== HASIL AKURASI ===")
    for model, acc in results.items():
        print(f"{model:<15}: {acc:.4f}")

    return knn, dt, rf, results


# ==========================================================
# 4. Evaluasi Detail
# ==========================================================
def evaluasi(model, X_test, y_test, nama_model):
    y_pred = model.predict(X_test)

    print(f"\n=== EVALUASI {nama_model} ===")
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))


# ==========================================================
# 5. Prediksi Data Baru
# ==========================================================
def prediksi_baru(model, scaler=None, use_scaling=False):

    print("\n=== PREDIKSI DATA BARU ===")

    data_baru = np.array([
        [3.5, 6, 3_000_000, 3],
        [2.8, 4, 8_000_000, 2],
        [3.7, 7, 4_000_000, 4],
    ])

    if use_scaling:
        data_baru = scaler.transform(data_baru)

    hasil = model.predict(data_baru)

    for i, h in enumerate(hasil):
        status = "Layak" if h == 1 else "Tidak Layak"
        print(f"Mahasiswa {i+1}: {status}")


# ==========================================================
# MAIN PROGRAM
# ==========================================================
if __name__ == "__main__":

    print("="*50)
    print("Klasifikasi Kelayakan Mahasiswa")
    print("="*50)

    df = buat_dataset()
    print("\nContoh Data:")
    print(df.head())

    X_train, X_test, y_train, y_test, X_train_scaled, X_test_scaled, scaler = preprocessing(df)

    knn, dt, rf, results = train_model(
        X_train, X_test, y_train, y_test,
        X_train_scaled, X_test_scaled
    )

    best_model_name = max(results, key=results.get)
    print(f"\nModel Terbaik: {best_model_name}")

    if best_model_name == "KNN":
        evaluasi(knn, X_test_scaled, y_test, "KNN")
        prediksi_baru(knn, scaler, True)
    elif best_model_name == "Decision Tree":
        evaluasi(dt, X_test, y_test, "Decision Tree")
        prediksi_baru(dt)
    else:
        evaluasi(rf, X_test, y_test, "Random Forest")
        prediksi_baru(rf)
