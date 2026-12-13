import pdfplumber
from docx import Document
import os

#Extracting text from pdf file
def extract_pdf_text(file_path):
    extracted_text = ""
    #Open Pdf file
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                extracted_text += page_text + "\n"
    return extracted_text

#Extracting text from docx file
def extract_docx_text(file_path):
    #Open word document
    doc = Document(file_path)
    extracted_text = []
    #Extract paragraphs text
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            extracted_text.append(paragraph.text)

    #Extract tables text
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    extracted_text.append(cell.text)
    return "\n".join(extracted_text)

#Extract text from resume
def extract_resume_text(resume):
    if not os.path.exists(resume):
        raise FileNotFoundError("Resume File Not Found!! Please check the path.")
    #Identify file extension
    extension = os.path.splitext(resume)[1].lower()
    if extension == ".pdf":
        return extract_pdf_text(resume)
    elif extension == ".docx":
        return extract_docx_text(resume)
    else:
        raise ValueError("Only pdf and docx files allowed.")

#Testing Resume Parser
if __name__ == "__main__":
    resume = r"C:\\Users\\U  KISHORE\\OneDrive\\ドキュメント\\Artificial Intelligence Internship\\Buildaton\\Resume.pdf"
    try:
        resume_text = extract_resume_text(resume)
        if resume_text.strip():
            print("Resume text extracted successfully!")
            print("\nResume Text:\n", resume_text)
        else:
            print("Resume Text Not Found!")
    except Exception as error:
        print("Error:", error)
