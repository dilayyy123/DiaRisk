"""Kaggle'dan veriyi indirir, modeli egitir, model.joblib olarak kaydeder."""
import glob
import os
import sys

import joblib
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["HighBP", "HighChol", "BMI", "Smoker", "Stroke", "HeartDiseaseorAttack",
            "PhysActivity", "Fruits", "Veggies", "HvyAlcoholConsump", "GenHlth",
            "DiffWalk", "Sex", "Age"]
TARGET = "Diabetes_binary"
FILE = "diabetes_binary_health_indicators_BRFSS2015.csv"
HERE = os.path.dirname(os.path.abspath(__file__))


def find_csv():
    # Elle indirdiyseniz dosyayi bu klasore koymaniz yeterli
    local = os.path.join(HERE, FILE)
    if os.path.exists(local):
        return local
    import kagglehub
    print("Veri Kaggle'dan indiriliyor...")
    folder = kagglehub.dataset_download("alexteboul/diabetes-health-indicators-dataset")
    return glob.glob(os.path.join(folder, "**", FILE), recursive=True)[0]


def main():
    try:
        df = pd.read_csv(find_csv())
    except Exception as e:
        sys.exit(f"Veri alinamadi: {e}\nREHBER.txt icindeki 'Veri inmezse' bolumune bakin.")
    X_train, X_test, y_train, y_test = train_test_split(
        df[FEATURES], df[TARGET], test_size=0.2, random_state=42, stratify=df[TARGET])
    candidates = {
        "Lojistik Regresyon": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "Rastgele Orman": RandomForestClassifier(n_estimators=100, min_samples_leaf=50,
                                                 random_state=42, n_jobs=-1),
        "Gradient Boosting": HistGradientBoostingClassifier(random_state=42),
    }
    # Diyabetliler azinlikta oldugu icin esik 0.5 degil, verideki ortalama oran
    threshold = float(y_train.mean())
    results, models = [], {}
    for name, model in candidates.items():
        print(f"Egitiliyor: {name}")
        model.fit(X_train, y_train)
        p = model.predict_proba(X_test)[:, 1]
        pred = (p >= threshold).astype(int)
        results.append({"name": name,
                        "auc": float(roc_auc_score(y_test, p)),
                        "accuracy": float(accuracy_score(y_test, pred)),
                        "recall": float(recall_score(y_test, pred)),
                        "matrix": confusion_matrix(y_test, pred, labels=[0, 1]).tolist()})
        models[name] = model
    best = max(results, key=lambda r: r["auc"])

    def rates(groups, labels):
        means = df.groupby(groups, observed=False)[TARGET].mean()
        return [{"label": labels[k], "rate": round(float(v) * 100, 1)}
                for k, v in means.items() if pd.notna(v)]

    ages = ["18-24", "25-29", "30-34", "35-39", "40-44", "45-49", "50-54",
            "55-59", "60-64", "65-69", "70-74", "75-79", "80+"]
    bmi_names = ["Zayıf", "Normal", "Fazla kilolu", "Obez"]
    bmi_groups = pd.cut(df["BMI"], [0, 18.5, 25, 30, 1000], right=False, labels=bmi_names)
    stats = {
        "Yaş grubuna göre": rates("Age", {i + 1: a for i, a in enumerate(ages)}),
        "Vücut kitle indeksine göre": rates(bmi_groups, {n: n for n in bmi_names}),
        "Tansiyona göre": rates("HighBP", {0: "Normal", 1: "Yüksek"}),
        "Egzersize göre": rates("PhysActivity", {0: "Yapmıyor", 1: "Yapıyor"}),
    }
    joblib.dump({"model": models[best["name"]], "best": best["name"], "results": results,
                 "stats": stats, "features": FEATURES, "rows": len(df),
                 "average": float(df[TARGET].mean())}, os.path.join(HERE, "model.joblib"))
    print(f"Bitti. {len(df)} kisi. En iyi model: {best['name']} (AUC {best['auc']:.2f})")


if __name__ == "__main__":
    main()
