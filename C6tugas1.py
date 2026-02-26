"""
==========================================================
 TUGAS 1 - Klasifikasi Dataset Wine
 Chapter 6: Machine Learning & AI
 Laboratorium Python & Dasar AI
 Universitas Muhammadiyah Makassar
==========================================================
"""

import numpy as np
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# ============================================
# 1. Load & Eksplorasi Dataset
# ============================================
def load_dan_eksplorasi():
    wine = load_wine()

    print("=" * 50)
    print("INFORMASI DATASET WINE")
    print("=" * 50)
    print(f"Jumlah sampel   : {wine.data.shape[0]}")
    print(f"Jumlah fitur    : {wine.data.shape[1]}")
    print(f"Nama fitur      : {wine.feature_names}")
    print(f"Nama kelas      : {list(wine.target_names)}")
    print(f"Distribusi kelas: {np.bincount(wine.target)}")

    print("\nContoh 5 data pertama:")
    for i in range(5):
        print(f"  Sampel {i+1}: {wine.data[i][:5]}... -> {wine.target_names[wine.target[i]]}")

    return wine.data, wine.target, wine.feature_names, wine.target_names


# ============================================
# 2. Preprocessing
# ============================================
def preprocessing(X, y):

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("\nDATA SPLIT")
    print(f"Training data : {len(X_train)}")
    print(f"Testing data  : {len(X_test)}")

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    return X_train, X_test, y_train, y_test, X_train_scaled, X_test_scaled, scaler


# ============================================
# 3. Model 1: KNN
# ============================================
def train_knn(X_train_scaled, X_test_scaled, y_train, y_test, target_names):

    print("\n=== KNN ===")
    k_values = [3, 5, 7]
    best_acc = 0
    best_model = None
    best_k = 0

    for k in k_values:
        knn = KNeighborsClassifier(n_neighbors=k)
        knn.fit(X_train_scaled, y_train)
        y_pred = knn.predict(X_test_scaled)
        acc = accuracy_score(y_test, y_pred)
        print(f"K={k} -> Accuracy: {acc:.4f}")

        if acc > best_acc:
            best_acc = acc
            best_k = k
            best_model = knn

    print(f"\nK terbaik: {best_k}")
    y_pred_best = best_model.predict(X_test_scaled)

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred_best, target_names=target_names))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred_best))

    return best_model, best_acc


# ============================================
# 4. Decision Tree
# ============================================
def train_decision_tree(X_train, X_test, y_train, y_test, target_names):

    print("\n=== DECISION TREE ===")
    dt = DecisionTreeClassifier(max_depth=5, random_state=42)
    dt.fit(X_train, y_train)

    y_pred = dt.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    print(f"Accuracy: {acc:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=target_names))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    return dt, acc


# ============================================
# 5. Random Forest
# ============================================
def train_random_forest(X_train, X_test, y_train, y_test, target_names):

    print("\n=== RANDOM FOREST ===")
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)

    y_pred = rf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    print(f"Accuracy: {acc:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=target_names))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    return rf, acc


# ============================================
# 6. Perbandingan Model
# ============================================
def perbandingan_model(knn_acc, dt_acc, rf_acc):

    print("\n=== PERBANDINGAN MODEL ===")

    models = {
        "KNN": knn_acc,
        "Decision Tree": dt_acc,
        "Random Forest": rf_acc
    }

    for name, acc in models.items():
        print(f"{name:<15}: {acc:.4f}")

    best = max(models, key=models.get)
    print(f"\nModel terbaik: {best}")
    return best


# ============================================
# 7. Prediksi Data Baru
# ============================================
def prediksi_data_baru(model, scaler, target_names, use_scaling=True):

    print("\n=== PREDIKSI DATA BARU ===")

    data_baru = np.array([
        [13.5, 2.0, 2.5, 18.0, 105.0, 2.8, 2.5, 0.3, 1.8, 5.0, 1.0, 3.0, 1200],
        [12.0, 1.5, 2.3, 20.0, 90.0, 2.0, 1.8, 0.4, 1.5, 4.0, 0.9, 2.5, 700],
        [13.0, 3.5, 2.4, 22.0, 120.0, 1.5, 0.8, 0.5, 1.2, 7.0, 0.7, 1.8, 500],
    ])

    if use_scaling:
        data_baru = scaler.transform(data_baru)

    pred = model.predict(data_baru)

    for i, p in enumerate(pred):
        print(f"Wine {i+1} -> {target_names[p]}")


# ============================================
# 8. Analisis
# ============================================
def analisis(best_model):
    print("\n" + "=" * 50)
    print("ANALISIS")
    print("=" * 50)
    print(f"""
Model terbaik berdasarkan accuracy adalah {best_model}.
Random Forest dan Decision Tree biasanya unggul karena mampu
menangani hubungan non-linear antar fitur.

KNN sangat bergantung pada scaling sehingga preprocessing
berpengaruh besar terhadap hasilnya.

Secara umum Random Forest lebih stabil dan direkomendasikan
untuk dataset seperti Wine.
""")


# ============================================
# MAIN PROGRAM
# ============================================
if __name__ == "__main__":

    X, y, feature_names, target_names = load_dan_eksplorasi()

    X_train, X_test, y_train, y_test, X_train_scaled, X_test_scaled, scaler = preprocessing(X, y)

    knn_model, knn_acc = train_knn(X_train_scaled, X_test_scaled, y_train, y_test, target_names)
    dt_model, dt_acc = train_decision_tree(X_train, X_test, y_train, y_test, target_names)
    rf_model, rf_acc = train_random_forest(X_train, X_test, y_train, y_test, target_names)

    best_model_name = perbandingan_model(knn_acc, dt_acc, rf_acc)

    if best_model_name == "KNN":
        prediksi_data_baru(knn_model, scaler, target_names, True)
    elif best_model_name == "Decision Tree":
        prediksi_data_baru(dt_model, scaler, target_names, False)
    else:
        prediksi_data_baru(rf_model, scaler, target_names, False)

    analisis(best_model_name)
