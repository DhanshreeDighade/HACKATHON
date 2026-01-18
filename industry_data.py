import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

# ---------- Load Data ----------
data = pd.read_csv("placement_data.csv")

# ---------- Encode TEXT to NUMBERS ----------
le_skill = LabelEncoder()
le_interest = LabelEncoder()
le_year = LabelEncoder()

data["skills"] = le_skill.fit_transform(data["skills"])
data["interest"] = le_interest.fit_transform(data["interest"])
data["year"] = le_year.fit_transform(data["year"])

# ---------- Features & Target ----------
X = data[["year", "skills", "interest", "cgpa"]]
y = data["placed"]   # 0 or 1

# ---------- Train Model ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)

# ---------- Accuracy ----------
accuracy = accuracy_score(y_test, model.predict(X_test))


# ---------- MAIN FUNCTION ----------
def analyze_student(year, skills, interest, cgpa):

    # Encode input SAME way
    year_encoded = le_year.transform([year])[0]
    skills_encoded = le_skill.transform([skills])[0]
    interest_encoded = le_interest.transform([interest])[0]

    input_data = [[year_encoded, skills_encoded, interest_encoded, float(cgpa)]]

    prediction = model.predict(input_data)[0]

    return {
        "placement_prediction": "Placed ✅" if prediction == 1 else "Not Placed ❌",
        "model_accuracy": round(accuracy * 100, 2)
    }
