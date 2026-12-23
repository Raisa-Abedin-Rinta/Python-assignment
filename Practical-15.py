from fpdf import FPDF

open("data.csv", "w").write("Name,Marks\nRaisa,85\nHabiba,78")
pdf = FPDF()
pdf.add_page()
pdf.set_font("Helvetica", size=14)
pdf.multi_cell(0, 10, open("data.csv").read())
pdf.output("report.pdf")
print("PDF report created")
