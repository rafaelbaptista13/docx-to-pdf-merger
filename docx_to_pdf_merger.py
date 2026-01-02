import os
import glob
import subprocess
import shutil
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from docx import Document
import io

# Set to True to use Microsoft Word (better compatibility, but shows prompts)
# Set to False to use LibreOffice (no prompts, but may have formatting issues)
USE_WORD = True

try:
    if USE_WORD:
        from docx2pdf import convert as word_convert
except ImportError:
    USE_WORD = False


def convert_docx_to_pdf(docx_folder, pdf_folder):
    """Convert all DOCX files in folder to PDF"""
    os.makedirs(pdf_folder, exist_ok=True)
    docx_files = glob.glob(os.path.join(docx_folder, "*.docx"))

    # Sort by numeric prefix
    docx_files.sort(key=lambda x: int(os.path.basename(x).split(" - ")[0]))

    for docx_file in docx_files:
        print(f"Converting {os.path.basename(docx_file)}...")
        output_pdf = os.path.join(
            pdf_folder, os.path.basename(docx_file).replace(".docx", ".pdf")
        )

        if USE_WORD:
            word_convert(docx_file, output_pdf)
        else:
            subprocess.run(
                [
                    "soffice",
                    "--headless",
                    "--convert-to",
                    "pdf",
                    "--outdir",
                    pdf_folder,
                    docx_file,
                ],
                check=True,
            )


def add_page_numbers(input_pdf, output_pdf):
    """Add page numbers to bottom right of each page"""
    reader = PdfReader(input_pdf)
    writer = PdfWriter()

    for page_num, page in enumerate(reader.pages, 1):
        # Create page number overlay
        packet = io.BytesIO()
        can = canvas.Canvas(packet, pagesize=letter)
        can.drawRightString(580, 30, str(page_num))  # Bottom right position
        can.save()

        # Merge overlay with original page
        packet.seek(0)
        overlay = PdfReader(packet)
        page.merge_page(overlay.pages[0])
        writer.add_page(page)

    with open(output_pdf, "wb") as output_file:
        writer.write(output_file)


def merge_pdfs_with_numbering(pdf_folder, output_file):
    """Merge all PDFs and add continuous page numbering"""
    pdf_files = glob.glob(os.path.join(pdf_folder, "*.pdf"))
    # Sort by numeric prefix
    pdf_files.sort(key=lambda x: int(os.path.basename(x).split(" - ")[0]))
    writer = PdfWriter()
    page_count = 1

    print("\nDocument index (first page of each document):")

    for pdf_file in pdf_files:
        reader = PdfReader(pdf_file)
        filename = os.path.basename(pdf_file).replace(".pdf", "")
        print(f"  {filename}: Page {page_count}")

        for page in reader.pages:
            # Create page number overlay
            packet = io.BytesIO()
            can = canvas.Canvas(packet, pagesize=letter)
            can.drawRightString(580, 30, str(page_count))
            can.save()

            # Merge overlay with page
            packet.seek(0)
            overlay = PdfReader(packet)
            page.merge_page(overlay.pages[0])
            writer.add_page(page)
            page_count += 1

    with open(output_file, "wb") as output:
        writer.write(output)


def main():
    docx_folder = "docx_files"  # Folder containing DOCX files
    pdf_folder = "temp_pdfs"  # Temporary folder for individual PDFs
    output_file = "merged_document.pdf"  # Final merged PDF

    print("Converting DOCX files to PDF...")
    convert_docx_to_pdf(docx_folder, pdf_folder)

    print("Merging PDFs and adding page numbers...")
    merge_pdfs_with_numbering(pdf_folder, output_file)

    # Don't clean up temporary files so you can modify them
    # shutil.rmtree(pdf_folder)

    print(f"Done! Merged PDF saved as: {output_file}")
    print(f"Temp PDFs kept in: {pdf_folder}")


if __name__ == "__main__":
    main()
