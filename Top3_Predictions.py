import joblib
import numpy as np
from sympy.stats.rv import probability

#Importing existing functions
from Resume_Parser import extract_resume_text
from Skill_Extractor import extract_skills
from Preprocessing import preprocess_text

#Loading the Trained Model
model = joblib.load("models/job_role_model.pkl")

#Read the Resume
resume = "C:\\Users\\U  KISHORE\\OneDrive\\ドキュメント\\Artificial Intelligence Internship\\Buildaton\\Resume.docx"
resume_text = extract_resume_text(resume)
#Extract Skills
skills = extract_skills(resume_text)
print("\nExtracted Skills: \n", skills)
#Convert skills into text
skills_text = " ".join(skills)

#Applying same Preprocessing used during training
processed_text = preprocess_text(skills_text)

#Predict Probabilities for all job roles
probabilities = model.predict_proba([processed_text])[0]
#Get all job roles
job_roles = model.classes_

#Finding Top 3 Predictions
top_3_indices = np.argsort(probabilities)[-3:][::-1]
print("\nTop 3 Job Roles:")
for rank, index in enumerate(top_3_indices, start=1):
    role = job_roles[index]
    percentage = round(probabilities[index] * 100, 2)
    print(f"{rank}. {role}: {percentage}%")