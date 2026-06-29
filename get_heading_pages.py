import win32com.client
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOC_PATH = os.path.join(BASE_DIR, "Road_Accident_Prediction_System_Report.docx")

def query_pages():
    if not os.path.exists(DOC_PATH):
        print("Document does not exist.")
        return
        
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    doc = word.Documents.Open(DOC_PATH)
    
    print("Finding headings and their page numbers...")
    # Go through all paragraphs
    for p in doc.Paragraphs:
        text = p.Range.Text.strip()
        if not text:
            continue
            
        # Check if it's a main heading
        is_heading = False
        if p.Style.NameLocal.startswith("Heading 1") or p.Style.NameLocal.startswith("Heading 2"):
            is_heading = True
        elif text.startswith("CHAPTER") or text in ["Bonafide Certificate", "Declaration", "Acknowledgement", "Abstract", "Table of Contents", "List of Figures", "List of Tables", "References", "Appendices"]:
            is_heading = True
            
        if is_heading:
            page = p.Range.Information(3) # 3 represents wdActiveEndAdjustedPageNumber
            print(f"Heading: '{text}' -> Page {page}")
            
    # Go through all shapes/inline shapes for figures
    print("\nFinding figures and their captions...")
    for p in doc.Paragraphs:
        text = p.Range.Text.strip()
        if text.startswith("Figure "):
            page = p.Range.Information(3)
            print(f"Figure: '{text}' -> Page {page}")
            
    print("\nFinding tables...")
    # For tables, we can find the paragraph immediately preceding each table, or find tables directly
    for i, t in enumerate(doc.Tables):
        page = t.Range.Information(3)
        print(f"Table {i+1} -> Page {page}")
        
    doc.Close()
    word.Quit()

if __name__ == '__main__':
    query_pages()
