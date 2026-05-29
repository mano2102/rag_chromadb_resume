from langchain_community.document_loaders import PyPDFLoader
from dotenv import load_dotenv

def load_pdf(path):
    loader= PyPDFLoader(path)
    return loader.load()
