import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# Dummy dataset (hackathon-friendly)
data = {
    "cgpa": [6, 7, 8, 9, 5, 7.5, 8.2, 6.8],
    "skills": [1,1,1,1,0,1,1,0],  # 1 = technical skill present
    "year": [4,4,4,4,3,3,4,2],
    "placed": [0,1,1,1,0,1,1,0]
}

df = pd.DataFrame(data)

X = df[["cgpa", "skills", "year"]]
y = df["placed"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)

model = LogisticRegression()
model.fit(X_train, y_train)

def predict_placement(cgpa, has_skill, year):
    pred = model.predict([[cgpa, has_skill, year]])[0]
    acc = accuracy_score(y_test, model.predict(X_test))
    cm = confusion_matrix(y_test, model.predict(X_test))
    return pred, acc, cm
