"""Web sitesi."""
import os

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request

HERE = os.path.dirname(os.path.abspath(__file__))
bundle = joblib.load(os.path.join(HERE, "model.joblib"))
app = Flask(__name__)
YES_NO = ["HighBP", "HighChol", "Smoker", "Stroke", "HeartDiseaseorAttack",
          "PhysActivity", "Fruits", "Veggies", "HvyAlcoholConsump", "DiffWalk", "Sex"]


def age_group(age):
    """Veri setindeki 13 yas grubu: 1 = 18-24, 2 = 25-29, ... 13 = 80+"""
    return 1 if age < 25 else min((age - 25) // 5 + 2, 13)


def probability(row):
    """Tek bir kisi icin diyabet olasiligi (yuzde)."""
    X = pd.DataFrame([row])[bundle["features"]]
    return float(bundle["model"].predict_proba(X)[0, 1]) * 100


# (alan, hedef deger, aciklama): hedefe gore riski artiran cevaplari bulmak icin
FACTORS = [("HighBP", 0, "Yüksek tansiyon"), ("HighChol", 0, "Yüksek kolesterol"),
           ("HeartDiseaseorAttack", 0, "Kalp hastalığı öyküsü"), ("Stroke", 0, "İnme öyküsü"),
           ("DiffWalk", 0, "Yürüme güçlüğü"), ("Smoker", 0, "Sigara geçmişi"),
           ("PhysActivity", 1, "Egzersiz yapmamak"), ("Fruits", 1, "Az meyve tüketimi"),
           ("Veggies", 1, "Az sebze tüketimi")]


def factors(row, risk):
    """Her cevabi tek tek degistirip riskin ne kadar dustugune bakar."""
    changes = [(label, risk - probability({**row, key: good}))
               for key, good, label in FACTORS if row[key] != good]
    if row["BMI"] >= 25:
        changes.append(("Fazla kilo", risk - probability({**row, "BMI": 24.9})))
    changes.sort(key=lambda c: c[1], reverse=True)
    return [{"label": l, "points": round(v, 1)} for l, v in changes if v >= 0.1]


def advice(row):
    tips = []
    if row["BMI"] >= 25:
        tips.append("Kilonuz için bir diyetisyen veya doktorla gerçekçi bir hedef belirleyin.")
    if not row["PhysActivity"]:
        tips.append("Haftada toplam 150 dakika tempolu yürüyüş hedefleyin (doktorunuz uygun görürse).")
    if not (row["Fruits"] and row["Veggies"]):
        tips.append("Her gün sebze ve meyve tüketmeye çalışın.")
    if row["HighBP"] or row["HighChol"]:
        tips.append("Tansiyon ve kolesterolünüzü düzenli takip ettirin.")
    tips.append("Açlık kan şekeri veya HbA1c testi için doktorunuza danışın.")
    return tips


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/analiz")
def analysis():
    return render_template("analiz.html", **{k: bundle[k] for k in
                           ("results", "best", "stats", "rows", "average")})


@app.post("/predict")
def predict():
    d = request.get_json(silent=True) or {}
    try:
        age, height, weight = int(d["age"]), float(d["height"]), float(d["weight"])
        row = {k: int(d[k]) for k in YES_NO}
        row["GenHlth"] = int(d["GenHlth"])
        assert 18 <= age <= 110 and 120 <= height <= 230 and 30 <= weight <= 300
        assert all(row[k] in (0, 1) for k in YES_NO) and 1 <= row["GenHlth"] <= 5
    except (KeyError, ValueError, TypeError, AssertionError, OverflowError):
        return jsonify(error="Lütfen tüm alanları doğru doldurun (yaş 18 ve üzeri)."), 400
    bmi = weight / (height / 100) ** 2
    row.update(BMI=bmi, Age=age_group(age))
    risk = probability(row)
    return jsonify(risk=round(risk, 1), average=round(bundle["average"] * 100, 1),
                   bmi=round(bmi, 1), factors=factors(row, risk), advice=advice(row))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
