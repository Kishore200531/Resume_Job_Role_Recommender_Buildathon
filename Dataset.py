import pandas as pd

#Loading the skills and job roles dataset
skills_data = pd.read_csv("C:\\Users\\U  KISHORE\\OneDrive\\ドキュメント\\Artificial Intelligence Internship\\Buildaton\\Skills.csv")

#First 10 records
print("First 10 Records:\n", skills_data.head(10))
#Dataset Information
print("\nDataset Information:\n", skills_data.info())

#Check for Null values
print("\nNull Values:\n", skills_data.isnull().sum())
#Check for Duplicate Values
print("\nDuplicate Records:\n", skills_data.duplicated().sum())
