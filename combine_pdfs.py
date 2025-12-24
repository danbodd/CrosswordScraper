"""
Script to combine multiple PDF files into a single PDF
"""
from PyPDF2 import PdfMerger
from pathlib import Path
import sys

def combine_pdfs(input_dir, output_file):
    """
    Combine all PDF files in a directory into a single PDF
    
    Args:
        input_dir: Path to directory containing PDF files
        output_file: Path for the output combined PDF
    """
    input_path = Path(input_dir)
    
    if not input_path.exists():
        print(f"Error: Directory '{input_dir}' does not exist")
        return False
    
    # Get all PDF files and sort them
    pdf_files = sorted(input_path.glob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in '{input_dir}'")
        return False
    
    print(f"Found {len(pdf_files)} PDF files to combine")
    print("=" * 60)
    
    # Create PDF merger
    merger = PdfMerger()
    
    # Add each PDF
    for i, pdf_file in enumerate(pdf_files, 1):
        try:
            print(f"[{i}/{len(pdf_files)}] Adding: {pdf_file.name}")
            merger.append(str(pdf_file))
        except Exception as e:
            print(f"  Warning: Could not add {pdf_file.name}: {e}")
    
    # Write the combined PDF
    try:
        print("\n" + "=" * 60)
        print(f"Writing combined PDF to: {output_file}")
        merger.write(output_file)
        merger.close()
        
        output_path = Path(output_file)
        file_size_mb = output_path.stat().st_size / (1024 * 1024)
        
        print(f"✓ Successfully created combined PDF!")
        print(f"  File: {output_path.absolute()}")
        print(f"  Size: {file_size_mb:.2f} MB")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"Error writing combined PDF: {e}")
        return False

def main():
    """Main execution function"""
    print("=" * 60)
    print("PDF Combiner")
    print("=" * 60)
    print()
    
    # Configuration
    input_dir = "observer_crosswords"
    output_file = "observer_crosswords_combined.pdf"
    
    # Allow command line arguments
    if len(sys.argv) > 1:
        input_dir = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    
    combine_pdfs(input_dir, output_file)

if __name__ == "__main__":
    main()
