import re

#Defining Skills and their another names
Skill_Data = {"Python": ["python", "python programming"],
    "Java": ["java", "java programming"],
    "C++": ["c++"],
    "JavaScript": ["javascript", "js"],
    "SQL": ["sql", "structured query language"],
    "MySQL": ["mysql"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning", "dl"],
    "Artificial Intelligence": ["artificial intelligence", "ai"],
    "Natural Language Processing": ["natural language processing", "nlp"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "Keras": ["keras"],
    "PyTorch": ["pytorch"],
    "HTML": ["html"],
    "CSS": ["css"],
    "React": ["react", "react.js"],
    "Django": ["django"],
    "Flask": ["flask"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure", "microsoft azure"],
    "Docker": ["docker"],
    "Jenkins": ["jenkins"],
    "Linux": ["linux"],
    "Networking": ["networking", "computer networks"],
    "Power BI": ["power bi"],
    "Excel": ["excel", "microsoft excel"]}

def extract_skills(resume_text):
    extracted_skills = []
    text = resume_text.lower()
    #Check every skill
    for skill, aliases in Skill_Data.items():
        for alias in aliases:
            #Match complete skill terms
            pattern = r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])"
            if re.search(pattern, text):
                extracted_skills.append(skill)
                break
    return extracted_skills

#Testing Skill Extractor
if __name__ == "__main__":
    simple_resume_text = """
    I have knowledge of Python, Java and SQL.
    I have worked on Machine Learning projects using Pandas, NumPy, Scikit-learn and TensorFlow.
    I also know HTML, CSS, JavaScript and React.
    I have basic knowledge of AWS and Docker.
    """

    skills = extract_skills(simple_resume_text)
    print("Extracted Skills:")
    for skill in skills:
        print(skill)
    print("\nTotal Skills:", len(skills))