import requests
import fitz  # PyMuPDF
import os

def download_and_parse_pdf(url: str, save_dir: str = "data/pdfs") -> str:
    """
    Downloads a PDF from a URL and extracts its text.
    """
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    # 1. Generate a filename from the URL
    filename = url.split("/")[-1]
    if not filename.endswith(".pdf"):
        filename += ".pdf"
    
    file_path = os.path.join(save_dir, filename)

    try:
        # 2. Download the file
        print(f"Downloading: {url}")
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        
        with open(file_path, "wb") as f:
            f.write(response.content)

        # 3. Parse with PyMuPDF
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        
        return text[:10000]  # Return first 10k chars to keep LLM context clean
    
    except Exception as e:
        print(f" Failed to process {url}: {e}")
        return ""