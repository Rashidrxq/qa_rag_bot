from pypdf import PdfReader      # To read PDF files
import os                        # To access files in folders


    # pypdf lets you open and read PDF files.

    # os handles folder paths and file listings.

#2 Specify the path to the folder containing PDF documents
docs_folder = "./Backend/docs"   # Relative path to your docs folder


#3. Get a list of all PDF files in the specified directory
pdf_files = [f for f in os.listdir(docs_folder) if f.endswith(".pdf")]
print("Found PDF files:", pdf_files)


#4. Loop through each PDF file and extract text
for pdf_name in pdf_files:
    pdf_path = os.path.join(docs_folder, pdf_name)
    reader = PdfReader(pdf_path)       # Open PDF
    print(f"Reading {pdf_name}...")    # Progress info

    all_text = ""                      # Store all extracted text for this PDF

    for page_num, page in enumerate(reader.pages):  # Loop through every page
        text = page.extract_text()     # Get text from page
        if text:                      # If the page has text
            all_text += f"\n--- Page {page_num+1} ---\n{text}"     # Add page separator

    # Preview the first 1000 characters (optional)
    print(f"Preview of extracted text from {pdf_name}:\n{all_text[:1000]}...\n")


 #5. Here you could save all_text to a file or database as needed
with open(f"{pdf_name}_text.txt", "w", encoding="utf-8") as out_file:
    out_file.write(all_text)



# 
# Suppose you extracted all text into 'all_text'
paragraphs = [p.strip() for p in all_text.split('\n\n') if len(p.strip()) > 50]

chunks = []
for idx, para in enumerate(paragraphs):
    chunk = {
        "chunk_id": idx + 1,
        "text": para
    }
    chunks.append(chunk)

print("Number of chunks created:", len(chunks))
print("Sample chunk:\n", chunks[0])
