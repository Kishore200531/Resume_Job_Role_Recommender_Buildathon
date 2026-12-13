import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix

#Importing Preprocessing Function
from Preprocessing import preprocess_text

#Load Dataset
df = pd.read_csv("C:\\Users\\U  KISHORE\\OneDrive\\ドキュメント\\Artificial Intelligence Internship\\Buildaton\\Skills.csv")
#Remove Null values
df = df.dropna(subset=["skills", "job_role"]).copy()
#Preprocess skill text
df["skills"] = df["skills"].astype(str).apply(preprocess_text)
#Remove empty skills
df = df[df["skills"].str.strip() != ""]
#Remove exact duplicates
df = df.drop_duplicates(subset=["skills", "job_role"])

#Display dataset information
print("Dataset Shape:", df.shape)
print("\nJob Role Distribution:")
print(df["job_role"].value_counts())

#Splitting Dataset
X = df["skills"]
y = df["job_role"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print("\nTraining Set:", len(X_train))
print("Test Set:", len(X_test))

#Creating Machine Learning Pipeline
model = Pipeline([("tfidf", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)),
                  ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42))])
#Model Training
print("\nTraining Model:")
model.fit(X_train, y_train)
print("Training Completed!!")

#Making Predictions
y_pred = model.predict(X_test)
#Model Evaluation
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average="macro", zero_division=0)
recall = recall_score(y_test, y_pred, average="macro", zero_division=0)
f1 = f1_score(y_test, y_pred, average="macro", zero_division=0)
print("\nModel Evaluation:")
print("Accuracy:", round(accuracy*100, 2), "%")
print("Precision:", round(precision*100, 2), "%")
print("Recall:", round(recall*100, 2), "%")
print("F1 Score:", round(f1*100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

#Saving Trained Model
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/job_role_model.pkl")
print("\nModel saved!")