import pdfplumber
import io
import logging

logger = logging.getLogger(__name__)

def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """
    Extracts text from a raw PDF file in bytes using pdfplumber.
    Cleans and normalizes the resulting text.
    """
    if not pdf_bytes:
        logger.warning("Empty PDF bytes provided to parser.")
        return ""

    try:
        text_content = []
        # Open PDF from bytes stream
        with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text()
                if page_text:
                    text_content.append(page_text)
                else:
                    logger.debug(f"No text found on page {i + 1} of the PDF.")

        raw_text = "\n".join(text_content)
        
        # Clean and normalize text
        # Remove trailing and leading whitespaces for each line
        lines = [line.strip() for line in raw_text.splitlines()]
        # Filter empty lines
        cleaned_lines = [line for line in lines if line]
        
        normalized_text = "\n".join(cleaned_lines)
        return normalized_text

    except Exception as e:
        logger.error(f"Error occurred while parsing PDF: {str(e)}", exc_info=True)
        raise ValueError(f"Failed to parse PDF: {str(e)}")
