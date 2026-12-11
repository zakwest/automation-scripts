from PyPDF2 import PdfMerger
import sys, glob
merger = PdfMerger()
for f in sorted(glob.glob("*.pdf")):
    merger.append(f)
merger.write("merged.pdf")
merger.close()
