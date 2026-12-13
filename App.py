import streamlit as st
import joblib
import numpy as np
import tempfile
import os, sys

#Importing functions
from Resume_Parser import extract_resume_text
from  Skill_Extractor import extract_skills
from Preprocessing import preprocess_text

#Loading Trained Model
model_path = os.path.join(
    os.path.dirname(__file__), "models", "job_role_model.pkl")

model = joblib.load(model_path)

#Settings for Streamlit Page
st.set_page_config(page_title="Resume Job Predictor", page_icon="logo.jpg", layout="centered")
st.title("Resume-Based Job Role Predictor")
st.write("Upload your Resume")

#Upload Resume
uploaded_file = st.file_uploader("Upload Your Resume", type=["pdf", "docx"])
#Process Resume
if uploaded_file is not None:
    #Save uploaded file temporarily
    file_extension = os.path.splitext(uploaded_file.name)[1].lower()

    with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as temp_file:
        temp_file.write(uploaded_file.getvalue())
        temp_path = temp_file.name

    try:
        #Extract Resume text
        resume_text = extract_resume_text(temp_path)
        if not resume_text.strip():
            st.warning("No Resume Text Provided!! Upload Text based Resume.")
        else:
            #Extract skills
            skills = extract_skills(resume_text)
            st.subheader("Extracted Resume Skills")
            if skills:
                st.write(", ".join(skills))
            else:
                st.warning("No Resume Skills Found!")

            #Preprocess Skills
            skills_text = " ".join(skills)
            processed_text = preprocess_text(skills_text)
            if processed_text.strip():
                #Predict Probabilities
                probabilities = model.predict_proba([processed_text])[0]
                #Get Job roles
                job_roles = model.classes_

                #Find Top 3 Predictions
                top3_indices = np.argsort(probabilities)[-3:][::-1]

                #Displaying Predictions
                st.subheader("Top 3 Resume Job Roles")
                for rank, index in enumerate(top3_indices, start=1):
                    role = job_roles[index]
                    percentage = probabilities[index] * 100

                    st.write(f"**{rank}. {role}**")
                    st.progress(float(probabilities[index]))
                    st.caption(f"Model Probability: {percentage:.2f}%")
            else:
                st.warning("Unable to Predict!! No Skills Found!!")

    except Exception as error:
        st.error(f"Something went wrong! {error}")

    finally:
        #Delete temporarily uploaded file
        if os.path.exists(temp_path):
            os.remove(temp_path)
