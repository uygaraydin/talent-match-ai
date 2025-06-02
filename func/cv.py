from langchain_community.document_loaders import PDFPlumberLoader
import re

def cv_loader(cv_pdf: str) -> str:
    loader = PDFPlumberLoader(cv_pdf)
    docs = loader.load()
    
    # Tüm sayfaları birleştir
    full_text = "\n".join(doc.page_content for doc in docs)

    # Türkçe karakterleri koruyarak özel karakter temizliği
    cleaned_text = re.sub(r"[^\w\sçğıöşüÇĞİÖŞÜ.,;:!?()@&%-]", "", full_text)

    # Küçük harfe çevir + çoklu boşlukları sadeleştir
    cleaned_text = re.sub(r"\s+", " ", cleaned_text).strip().lower()

    return cleaned_text



