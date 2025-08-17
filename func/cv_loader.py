from langchain_community.document_loaders import PDFPlumberLoader
import re

def cv_loader(cv_pdf: str) -> str:
   """
   Loads and cleans text from a PDF CV file.
   Returns clean text ready for AI analysis.
   """
   
   # Load PDF file using PDFPlumber
   loader = PDFPlumberLoader(cv_pdf)
   docs = loader.load()
   
   # Combine all pages into one text
   full_text = "\n".join(doc.page_content for doc in docs)
   
   # Remove special characters but keep Turkish letters
   cleaned_text = re.sub(r"[^\w\sçğıöşüÇĞİÖŞÜ.,;:!?()@&%-]", "", full_text)
   
   # Convert to lowercase and fix multiple spaces
   cleaned_text = re.sub(r"\s+", " ", cleaned_text).strip().lower()
   
   return cleaned_text

