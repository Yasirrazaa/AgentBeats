import pymupdf4llm
import pathlib
import sys
import os

def convert_pdf_to_md(pdf_path, output_path=None):
    if not os.path.exists(pdf_path):
        print(f"Error: File {pdf_path} not found.")
        return

    print(f"Converting {pdf_path}...")
    
    # pymupdf4llm.to_markdown returns the markdown string.
    # It handles tables, basic layout, etc.
    md_text = pymupdf4llm.to_markdown(pdf_path)
    
    if output_path is None:
        output_path = str(pathlib.Path(pdf_path).with_suffix(".md"))
        
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md_text)
        
    print(f"Successfully converted to {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_md.py <path_to_pdf>")
        # Default to the known file if no argument provided (for easier testing)
        default_pdf = "../agentbeats-competition-info-session-deck.pdf"
        if os.path.exists(default_pdf):
             convert_pdf_to_md(default_pdf)
        else:
            sys.exit(1)
    else:
        convert_pdf_to_md(sys.argv[1])
