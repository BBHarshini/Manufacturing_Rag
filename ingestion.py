
from pathlib import Path

import pandas as pd
from pypdf import PdfReader
from docx import Document as WordDocument

from langchain_core.documents import Document


def extract_pdf(file_path):
    """Extract selectable text from PDF pages."""

    reader = PdfReader(str(file_path))
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": file_path.name,
                        "page": page_number,
                        "document_type": "pdf",
                        "extraction_method": "PyPDF"
                    }
                )
            )

    return documents


def extract_excel(file_path):
    """Extract data from all Excel worksheets."""

    sheets = pd.read_excel(
        file_path,
        sheet_name=None,
        engine="openpyxl"
    )

    documents = []

    for sheet_name, dataframe in sheets.items():

        dataframe = dataframe.fillna("")

        # Convert worksheet data into readable text
        text = dataframe.to_string(index=False)

        if text.strip():
            documents.append(
                Document(
                    page_content=(
                        f"Worksheet: {sheet_name}\n\n{text}"
                    ),
                    metadata={
                        "source": file_path.name,
                        "sheet": str(sheet_name),
                        "document_type": "excel",
                        "extraction_method": "Pandas"
                    }
                )
            )

    return documents


def extract_word(file_path):
    """Extract paragraphs and tables from Word documents."""

    doc = WordDocument(str(file_path))

    sections = []

    # Extract paragraphs
    for paragraph in doc.paragraphs:

        if paragraph.text.strip():
            sections.append(paragraph.text)

    # Extract tables
    for table_number, table in enumerate(doc.tables, start=1):

        sections.append(f"\nTable {table_number}:")

        for row in table.rows:

            row_text = " | ".join(
                cell.text.strip()
                for cell in row.cells
            )

            sections.append(row_text)

    text = "\n".join(sections)

    if not text.strip():
        return []

    return [
        Document(
            page_content=text,
            metadata={
                "source": file_path.name,
                "document_type": "word",
                "extraction_method": "python-docx"
            }
        )
    ]


def extract_text_file(file_path):
    """Extract text from TXT files."""

    text = file_path.read_text(
        encoding="utf-8",
        errors="replace"
    )

    if not text.strip():
        return []

    return [
        Document(
            page_content=text,
            metadata={
                "source": file_path.name,
                "document_type": "text",
                "extraction_method": "Python"
            }
        )
    ]


def extract_documents(file_path):
    """
    Main ingestion function.

    Returns a list of LangChain Document objects.
    """

    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    if not file_path.is_file():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    if extension == ".pdf":
        return extract_pdf(file_path)

    elif extension in [".xlsx", ".xlsm"]:
        return extract_excel(file_path)

    elif extension == ".docx":
        return extract_word(file_path)

    elif extension == ".txt":
        return extract_text_file(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {extension}. "
            "Supported formats: PDF, XLSX, XLSM, DOCX, TXT."
        )
