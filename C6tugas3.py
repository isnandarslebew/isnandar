"""
TUGAS 3 - Perbandingan Model Klasifikasi
Chapter 6 - Machine Learning
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# ==================================================
# DATASET
# ==================================================

data = {
    "tugas":  [85, 70, 60, 90, 75, 55, 40, 95, 88, 72],
    "uts":    [80, 65, 58, 92, 70, 50, 45, 96, 84, 68],
    "uas":    [88, 60, 55, 94, 73, 48, 42, 98, 86, 70],
    "layak":  [1, 1, 0, 1, 1, 0, 0, 1, 1, 1]  # 1 = Layak, 0 = Tidak Layak
}

df = pd.DataFrame(data)

X = df[["tugas", "uts", "uas"]]
y = df["layak"]

# ==================================================
# SPLIT DATA (PAKAI STRATIFY AGAR STABIL)
# ==================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)

# ==================================================
# SCALING (UNTUK MODEL YANG PERLU)
# ==================================================

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ==================================================
# INISIALISASI MODEL
# ==================================================

models = {
    "KNN": KNeighborsClassifier(n_neighbors=3),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42)
}

# ==================================================
# TRAIN & EVALUASI
# ==================================================

print("\n==============================")
print("HASIL PERBANDINGAN MODEL")
print("==============================")

for name, model in models.items():

    # KNN pakai data yang sudah discale
    if name == "KNN":
        model.fit(X_train_scaled, y_train)
        y_pred = model.predict(X_test_scaled)
    else:
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

    print(f"\n=== {name} ===")

    acc = accuracy_score(y_test, y_pred)
    print(f"Accuracy : {acc:.2f}")

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    print("Classification Report:")
    print(classification_report(y_test, y_pred))


# ==================================================
# PREDIKSI DATA BARU
# ==================================================

print("\n==============================")
print("PREDIKSI DATA BARU")
print("==============================")

data_baru = pd.DataFrame(
    [[78, 75, 80]],
    columns=["tugas", "uts", "uas"]
)

data_scaled = scaler.transform(data_baru)

print("Nilai:", data_baru.values[0])

for name, model in models.items():

    if name == "KNN":
        pred = model.predict(data_scaled)[0]
    else:
        pred = model.predict(data_baru)[0]

    hasil = "LAYAK" if pred == 1 else "TIDAK LAYAK"
    print(f"{name} -> {hasil}")
