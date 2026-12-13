# Resume-Based Job Role Recommender

The Resume-Based Top 3 Job Role Recommender is an Artificial Intelligence and Machine Learning project that analyses a candidate's resume and recommends the top three suitable job roles based on their technical skills.

The application allows users to upload their resumes in PDF or DOCX format. It extracts the resume text, identifies relevant skills, processes the extracted information, and uses a trained Machine Learning model to predict suitable job roles.

The project uses TF-IDF Vectorization and Logistic Regression for text representation and classification. A Streamlit web interface provides a simple and interactive way to upload resumes and view recommendations.

#Key Features

Upload resumes in PDF and DOCX formats.

Automatically extract text from uploaded resumes.

Identify technical skills using a predefined skill database.

Preprocess extracted skills for machine learning.

Predict the top three suitable job roles.

Display model probability estimates for each recommendation.

Interactive and user-friendly Streamlit interface.

#Tools and Technologies Used

Programming Language: Python

Frontend / Web Framework: Streamlit

Machine Learning: Scikit-learn

Algorithm: Logistic Regression

Feature Extraction: TF-IDF Vectorizer

Libraries: NumPy, Joblib, pdfplumber, python-docx

Development Environment: VS Code / PyCharm

#How to Run the Project

Step 1: Navigate to the Project Folder

cd Resume-Job-Role-Recommender

Step 2: Install Required Libraries

pip install streamlit numpy pandas scikit-learn joblib pdfplumber python-docx

Step 3: Check Project Files

Make sure the project contains the following important files:

App.py – Main Streamlit application.

Resume_Parser.py – Extracts text from resumes.

Skill_Extractor.py – Identifies technical skills.

Preprocessing.py – Cleans and preprocesses text.

job_role_model.pkl – Trained machine learning model.

Skills.csv – Training dataset.

Step 4: Run the Application

Execute the following command in the terminal:

streamlit run App.py

Click Ctrl + C for stopping the application.

Step 5: Operate the Application

Open the application using the local URL displayed in the terminal, usually http://localhost:8501.

Click the resume upload option.

Select your resume in PDF or DOCX format.

The application extracts the resume text and identifies technical skills.

View the extracted skills.

View the top three recommended job roles along with their model probability estimates.

#Machine Learning Workflow

Resume Upload -> Resume Text Extraction -> Skill Extraction -> Text Preprocessing -> 
TF-IDF Vectorization ->Logistic Regression Model -> Top 3 Job Role Predictions -> Display Results

#Future Enhancements

Integrate real-time job vacancy recommendations.

Improve skill extraction using advanced NLP techniques.

Support scanned PDF resumes using OCR.

Deploy the application online for public access.

Improve prediction accuracy using a larger and more diverse dataset.

#Project Purpose

This project demonstrates the practical application of Artificial Intelligence, Natural Language Processing concepts, and Machine Learning in career guidance. It helps candidates explore potential job roles based on the skills mentioned in their resumes.
