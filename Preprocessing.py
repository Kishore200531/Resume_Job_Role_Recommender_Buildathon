import re

def preprocess_text(text):
    text = text.lower()

    #Remove unwanted special characters
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    #Replace multiple spaces with single space
    text = re.sub(r"\s+", " ", text)
    #Remove extra spaces
    text = text.strip()

    return text

#Testing Preprocessing
if __name__ == "__main__":
    simple_skills_text = """
    Python, SQL, Machine Learning,
    Pandas, NumPy, TensorFlow!!!
    """

    preprocessed_text = preprocess_text(simple_skills_text)
    print("Original Text:\n", simple_skills_text)
    print("Preprocessed Text:\n", preprocessed_text)
