# DOCX to PDF Merger

Converts multiple DOCX files to PDF, merges them into one document, and adds page numbers.

## Setup

1. Install LibreOffice:
```bash
brew install --cask libreoffice
```

2. Install Python dependencies:
```bash
uv sync
```

3. Create a folder named `docx_files` and place your DOCX files there

4. Run the script:
```bash
uv run python docx_to_pdf_merger.py
```

## Manual PDF Editing

If some PDFs need manual fixes:

1. Run the main script to create `temp_pdfs/` folder
2. Replace problematic PDFs in `temp_pdfs/` with manually converted ones
3. Merge only the PDFs:
```bash
uv run python merge_pdfs.py
```

## Output

- Creates `merged_document.pdf` with all documents merged and page numbers at bottom right
- Files are processed in numeric order (1, 2, 3... not alphabetical)
- Temporary PDF files are kept in `temp_pdfs/` for manual editing

## Requirements

- Python 3.7+
- LibreOffice (for headless DOCX to PDF conversion)
- uv (Python package manager)