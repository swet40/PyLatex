# Beam Shear Force & Bending Moment Report Generator

This project automatically generates a formatted engineering report PDF using **Python, PyLaTeX, TikZ, and PGFPlots**.  
The report includes:

- Title page and table of contents  
- Beam schematic image (Simply Supported Beam)  
- Input load table recreated using LaTeX (not an image)  
- Shear Force Diagram (SFD) plotted using TikZ/PGFPlots  
- Bending Moment Diagram (BMD) plotted using TikZ/PGFPlots  
- Summary section  

This submission is part of the **OSDAG Screening Task**.

---


---

## ⚙️ Requirements

### Python Libraries

Install required packages:

```sh
pip install pandas pylatex

```
## Run the Script
```sh
python main.py
```