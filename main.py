from pylatex import Document, Section, Subsection, Command, Figure, Tabular, NoEscape
import pandas as pd
import os

# -------------------------
# Load Data
# -------------------------
df = pd.read_excel("ForceTable.xlsx")

x = df["x"].tolist()
V = df["Shear force"].tolist()
M = df["Bending Moment"].tolist()

def format_coords(x, y):
    return " ".join([f"({a},{b})" for a, b in zip(x, y)])

tikz_sfd = format_coords(x, V)
tikz_bmd = format_coords(x, M)

# -------------------------
# Create Document
# -------------------------
doc = Document("report", documentclass="report")

# Required packages
doc.packages.append(NoEscape(r"\usepackage{graphicx}"))
doc.packages.append(NoEscape(r"\usepackage{pgfplots}"))
doc.packages.append(NoEscape(r"\pgfplotsset{compat=1.18}"))
doc.packages.append(NoEscape(r"\usepackage{float}"))
doc.packages.append(NoEscape(r"\usepackage{setspace}"))
doc.append(NoEscape(r"\onehalfspacing"))

# Title
doc.preamble.append(Command("title", "Beam Shear Force & Bending Moment Report"))
doc.preamble.append(Command("author", "Your Name"))
doc.preamble.append(Command("date", NoEscape(r"\today")))
doc.append(NoEscape(r"\maketitle"))
doc.append(NoEscape(r"\tableofcontents"))
doc.append(NoEscape(r"\newpage"))

# -------------------------
# Section: Introduction
# -------------------------
with doc.create(Section("Introduction")):
    doc.append("This report presents the shear force and bending moment analysis of a simply supported beam.")

    with doc.create(Subsection("Beam Description")):
        with doc.create(Figure(position="H")) as fig:
            fig.add_image("beam.png", width=NoEscape(r"0.6\textwidth"))
            fig.add_caption("Simply Supported Beam")

    with doc.create(Subsection("Data Source")):
        doc.append("Data imported from ForceTable.xlsx using pandas.")

# -------------------------
# Table Section
# -------------------------
with doc.create(Section("Input Data Table")):
    doc.append("The following table contains input load values.\n")
    
    with doc.create(Figure(position="H")):
        with doc.create(Tabular("|c|c|c|")) as table:
            table.add_hline()
            table.add_row([NoEscape(r"\textbf{x (m)}"),
                           NoEscape(r"\textbf{Shear Force (kN)}"),
                           NoEscape(r"\textbf{Bending Moment (kN·m)}")])
            table.add_hline()
            for i in range(len(df)):
                table.add_row([x[i], V[i], M[i]])
                table.add_hline()

# -------------------------
# TikZ Plots Section
# -------------------------
with doc.create(Section("Analysis")):

    with doc.create(Subsection("Shear Force Diagram (SFD)")):
        doc.append(NoEscape(fr"""
\begin{{figure}}[H]
\centering
\begin{{tikzpicture}}
\begin{{axis}}[
xlabel={{x (m)}},
ylabel={{Shear Force (kN)}},
width=14cm,height=6cm,grid=both]
\addplot[smooth,thick,blue] coordinates {{{tikz_sfd}}};
\end{{axis}}
\end{{tikzpicture}}
\caption{{Shear Force Diagram (SFD)}}
\end{{figure}}
        """))

    with doc.create(Subsection("Bending Moment Diagram (BMD)")):
        doc.append(NoEscape(fr"""
\begin{{figure}}[H]
\centering
\begin{{tikzpicture}}
\begin{{axis}}[
xlabel={{x (m)}},
ylabel={{Bending Moment (kN·m)}},
width=14cm,height=6cm,grid=both]
\addplot[smooth,thick,red] coordinates {{{tikz_bmd}}};
\end{{axis}}
\end{{tikzpicture}}
\caption{{Bending Moment Diagram (BMD)}}
\end{{figure}}
        """))

# -------------------------
# Summary
# -------------------------
with doc.create(Section("Summary")):
    doc.append(
        "The Shear Force Diagram (SFD) and Bending Moment Diagram (BMD) "
        "provide insights into structural behavior under applied loads."
    )

# -------------------------
# Export PDF (Overwrite Old)
# -------------------------
output_name = "Beam_Report"

if os.path.exists(output_name + ".pdf"):
    os.remove(output_name + ".pdf")

doc.generate_pdf(output_name, clean_tex=False)

print(" PDF Generated Successfully!")
