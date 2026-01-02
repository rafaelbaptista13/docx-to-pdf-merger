import os
import glob
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import io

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
    pdf_folder = "temp_pdfs"
    output_file = "merged_document.pdf"
    
    if not os.path.exists(pdf_folder):
        print(f"Error: {pdf_folder} folder not found!")
        return
    
    print("Merging PDFs and adding page numbers...")
    merge_pdfs_with_numbering(pdf_folder, output_file)
    
    print(f"Done! Merged PDF saved as: {output_file}")

if __name__ == "__main__":
    main()