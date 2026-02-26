"""
TUGAS 2 - Klasifikasi Kelayakan Mahasiswa
Nama  : Fajar Eka Alamsyah
NIM   : 10541100322
"""

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# ======================================
# 1. Dataset (dibuat lebih seimbang)
# ======================================

data = {
    "ipk": [3.8, 3.5, 2.1, 2.5, 3.2, 3.9, 2.0, 2.3, 3.6, 3.7,
            1.8, 2.2, 3.4, 3.0, 2.4, 3.3, 1.9, 2.6, 3.1, 2.8],

    "kehadiran": [95, 90, 60, 65, 85, 98, 55, 70, 92, 93,
                  50, 58, 88, 80, 67, 89, 52, 72, 84, 75],

    "layak": [
        1,1,0,0,1,1,0,0,1,1,
        0,0,1,1,0,1,0,0,1,0
    ]
}

df = pd.DataFrame(data)

X = df[["ipk", "kehadiran"]]
y = df["layak"]

# ======================================
# 2. Split dengan stratify (WAJIB)
# ======================================

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.3,
    random_state=42,
    stratify=y   # <<< ini solusi utama
)

# ======================================
# 3. Normalisasi
# ======================================

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# ======================================
# 4. Model
# ======================================

models = {
    "KNN": KNeighborsClassifier(n_neighbors=3),
    "Decision Tree": DecisionTreeClassifier(random_state=42)
}

print("="*50)
print("HASIL KLASIFIKASI KELAYAKAN MAHASISWA")
print("="*50)

for nama, model in models.items():

    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    print(f"\nModel: {nama}")
    print("-"*40)

    acc = accuracy_score(y_test, y_pred)
    print("Accuracy :", acc)

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred, labels=[0,1]))

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
