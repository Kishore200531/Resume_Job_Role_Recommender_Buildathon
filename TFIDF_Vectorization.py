import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

#Importing Preprocessing Function
from Preprocessing import preprocess_text

#Load Dataset
df = pd.read_csv("C:\\Users\\U  KISHORE\\OneDrive\\ドキュメント\\Artificial Intelligence Internship\\Buildaton\\Skills.csv")
#Preprocess skills Column
df["skills"] = df["skills"].fillna("").apply(preprocess_text)

#TF-IDF Vectorizer
vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2))
tfidf_matrix = vectorizer.fit_transform(df["skills"])
#Get features
feature_names = vectorizer.get_feature_names_out()
print("TF-IDF Feature names:\n", feature_names)
print("\nTF-IDF Matrix shape:\n", tfidf_matrix.shape)
print("\nNumerical Representation:\n", tfidf_matrix.toarray()[:5])
print("\nCorresponding Job roles:\n", df["job_role"].head())
