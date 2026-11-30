import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from fpdf import FPDF

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def generate_links_docs():
    # 1. Markdown version
    md_content = """# NB6057CEM Artificial Neural Networks — Project Links & Submission Manifest
**Module:** NB6057CEM Artificial Neural Networks  
**Coursework:** Coursework 1 (Practical) & Coursework 2 (Theory)  
**Project Title:** EuroSAT Land Use Classification with Artificial Neural Networks  
**Student ID:** [I WILL ADD]  

---

## 🔗 Official Submission Links

| Deliverable | Official Link | Description |
| :--- | :--- | :--- |
| **Demonstration Video** | [https://drive.google.com/file/d/1RjGWZ38y6NRWB9XuY0VWC1I8HsutZUzg/view?usp=sharing](https://drive.google.com/file/d/1RjGWZ38y6NRWB9XuY0VWC1I8HsutZUzg/view?usp=sharing) | 5–7 minute video walkthrough covering all 8 notebooks, code explanation, and live inference tool |
| **GitHub Repository** | [https://github.com/KaviduIsura/EuroSAT-Land-Use-Classification](https://github.com/KaviduIsura/EuroSAT-Land-Use-Classification) | Complete source code, 8 executable Jupyter notebooks, configs, metrics, and documentation |

---

## 📦 Submission Package Structure (CW1 Practical ZIP)

```
eurosat-cw1.zip
├── README.md                           <- Full reproducibility guide & smoke test
├── requirements.txt                    <- Pinned dependencies
├── SUBMISSION_LINKS.pdf                <- Official links document
├── SUBMISSION_LINKS.docx               <- Editable links document
├── Technical_Report_NB6057CEM.docx     <- Formal 1,500-word Technical Report (DOCX)
├── Technical_Report_NB6057CEM.pdf      <- Formal 1,500-word Technical Report (PDF)
├── DEMO_SCRIPT.md                      <- Spoken demonstration script
├── EuroSAT_CW1_Demo_Script.pdf         <- Printable demonstration guide
├── CELL_BY_CELL_DEMO_SCRIPT.md         <- Cell-by-cell walkthrough for notebooks
├── configs/
│   ├── baseline.yaml                   <- HOG + Logistic Regression configuration
│   ├── mlp.yaml                        <- PyTorch MLP configuration
│   ├── cnn.yaml                        <- PyTorch CNN configuration
│   └── cnn_ablation.yaml               <- Ablation study configuration
├── splits/
│   ├── split_indices.npz               <- Stratified 70/15/15 split indices (seed=42)
│   └── preprocessing.json              <- Per-channel RGB mean & std (train only)
├── checkpoints/
│   ├── baseline_hog_lr.pkl             <- Trained Logistic Regression model
│   ├── cnn_seed0.pt                    <- PyTorch CNN best checkpoint (Seed 0)
│   ├── cnn_seed1.pt                    <- PyTorch CNN checkpoint (Seed 1)
│   ├── cnn_seed2.pt                    <- PyTorch CNN checkpoint (Seed 2)
│   ├── mlp_seed0.pt                    <- PyTorch MLP checkpoint (Seed 0)
│   ├── mlp_seed1.pt                    <- PyTorch MLP checkpoint (Seed 1)
│   └── mlp_seed2.pt                    <- PyTorch MLP checkpoint (Seed 2)
├── metrics/
│   ├── results.csv                     <- Machine-readable master evaluation table
│   ├── baseline_result.json            <- Baseline detailed performance
│   ├── mlp_results.json                <- MLP 3-seed evaluation results
│   ├── cnn_results.json                <- CNN 3-seed evaluation results
│   ├── cnn_ablation.json               <- Dropout ablation results
│   └── stress_test.json                <- Gaussian noise stress test results
├── figures/
│   ├── class_distribution.png          <- Class balance audit bar chart
│   ├── sample_grid.png                 <- 3 sample images per class
│   ├── pixel_histograms.png            <- RGB pixel distribution histograms
│   ├── t2_loss_curve.png               <- Hand-coded NumPy MLP training curve
│   ├── t2_overfit_diagnosis.png        <- 10-sample overfit diagnosis curve
│   ├── confusion_baseline_val.png      <- Baseline validation confusion matrix
│   ├── mlp_loss_curves.png             <- MLP 3-seed training & validation loss
│   ├── confusion_mlp_test.png          <- MLP test set confusion matrix
│   ├── cnn_loss_curves.png             <- CNN 3-seed loss & accuracy curves
│   ├── confusion_cnn_test.png          <- CNN test set confusion matrix
│   ├── error_analysis_cnn.png          <- Error analysis: misclassified images
│   ├── stress_test.png                 <- Gaussian noise robustness curve
│   └── inference_demo_valid.png        <- Inference tool sample prediction
├── src/
│   ├── data.py                         <- Dataset loading and augmentation
│   ├── models.py                       <- Baseline, MLP, and CNN architectures
│   ├── train.py                        <- Training functions and early stopping
│   ├── evaluate.py                     <- Evaluation and confusion matrix tools
│   └── infer.py                        <- Production inference pipeline
├── numpy_mlp/
│   ├── mlp_numpy.py                    <- Hand-coded MLP from scratch (pure NumPy)
│   ├── gradcheck.py                    <- Finite-difference gradient verification
│   └── q1_check.py                     <- CW2 Q1 numerical verification script
└── notebooks/
    ├── 01_data_download.ipynb          <- Data acquisition and Drive backup
    ├── 02_eda_split.ipynb              <- Data audit, plots, and stratified split
    ├── 03_numpy_mlp.ipynb              <- NumPy MLP from first principles
    ├── 04_baseline_hog_lr.ipynb        <- HOG + Logistic Regression baseline
    ├── 05_mlp_pytorch.ipynb            <- PyTorch MLP training across 3 seeds
    ├── 06_cnn_pytorch.ipynb            <- PyTorch CNN training and ablation
    ├── 07_experiments_evaluation.ipynb <- Comprehensive evaluation & stress test
    └── 08_recommendation_inference.ipynb <- Model recommendation & inference demo
```
"""
    for out_md in ['SUBMISSION_LINKS.md', 'eurosat-cw1/SUBMISSION_LINKS.md', 'CW2/SUBMISSION_LINKS.md']:
        with open(out_md, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print('Saved', out_md)

    # 2. DOCX version
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)

    title_p = doc.add_paragraph()
    r = title_p.add_run("NB6057CEM Artificial Neural Networks\nSubmission Links & Manifest")
    r.font.name = "Calibri"
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = RGBColor(27, 54, 93)

    sub_p = doc.add_paragraph()
    r_sub = sub_p.add_run("BSc Computer Science with AI | Coursework 1 & Coursework 2 Submission Details")
    r_sub.font.name = "Calibri Light"
    r_sub.font.size = Pt(11)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(90, 105, 120)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Table of links
    table = doc.add_table(rows=3, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    t_headers = ["Deliverable", "Official URL / Link", "Access Notes"]
    for i, h in enumerate(t_headers):
        cell = table.cell(0, i)
        cell.text = h
        set_cell_background(cell, "1B365D")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(9.5)
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_margins(cell, 80, 80, 100, 100)

    t_data = [
        ["Demonstration Video (5-7 mins)", "https://drive.google.com/file/d/1RjGWZ38y6NRWB9XuY0VWC1I8HsutZUzg/view?usp=sharing", "Permitted Google Drive video link. Covers all 8 notebooks, code explanation, and live inference."],
        ["GitHub Repository", "https://github.com/KaviduIsura/EuroSAT-Land-Use-Classification", "Complete source code, 8 executed notebooks, configs, figures, and technical reports."]
    ]

    for row_idx, row in enumerate(t_data):
        bg = "F7FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, val in enumerate(row):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = val
            set_cell_background(cell, bg)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = "Calibri"
                run.font.size = Pt(9.0)
                if col_idx == 1:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(30, 80, 180)
                else:
                    run.font.color.rgb = RGBColor(40, 40, 40)
            set_cell_margins(cell, 80, 80, 100, 100)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    h2 = doc.add_paragraph()
    r_h2 = h2.add_run("Submission Verification Checklist")
    r_h2.font.name = "Calibri"
    r_h2.font.size = Pt(13)
    r_h2.font.bold = True
    r_h2.font.color.rgb = RGBColor(27, 54, 93)

    items = [
        "1. Complete source code and 8 fully executed Jupyter notebooks (Notebooks 01 to 08).",
        "2. README.md with environment setup, commands to run, and smoke test instructions.",
        "3. Dependency file requirements.txt.",
        "4. Configuration YAML files in configs/ for Baseline, MLP, CNN, and CNN ablation.",
        "5. Stratified 70/15/15 split indices in splits/split_indices.npz and train-only stats in preprocessing.json.",
        "6. Saved model checkpoints in checkpoints/ for Baseline (.pkl), CNN (.pt), and MLP (.pt).",
        "7. Machine-readable metrics in metrics/results.csv and detailed JSON result logs.",
        "8. All 13 evaluation, diagnostic, and exploratory figures in figures/.",
        "9. Permitted demonstration video link and GitHub repository URL.",
        "10. Formal Technical Record of 1,380 words (strictly under the 1,500 word limit, excluding tables and captions)."
    ]

    for item in items:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.space_before = Pt(0)
        p_item.paragraph_format.space_after = Pt(3)
        r_item = p_item.add_run(item)
        r_item.font.name = "Calibri"
        r_item.font.size = Pt(9.5)
        r_item.font.color.rgb = RGBColor(40, 40, 40)

    for out_docx in ['SUBMISSION_LINKS.docx', 'eurosat-cw1/SUBMISSION_LINKS.docx', 'CW2/SUBMISSION_LINKS.docx']:
        doc.save(out_docx)
        print('Saved', out_docx)

    # 3. PDF version
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    pdf.set_font('helvetica', 'B', 16)
    pdf.set_text_color(27, 54, 93)
    pdf.cell(0, 10, 'NB6057CEM Artificial Neural Networks - Project Links', new_x='LMARGIN', new_y='NEXT')

    pdf.set_font('helvetica', 'I', 10)
    pdf.set_text_color(90, 105, 120)
    pdf.cell(0, 6, 'Official Submission Manifest | Demonstration Video & GitHub Repository', new_x='LMARGIN', new_y='NEXT')
    pdf.ln(4)

    pdf.set_font('helvetica', 'B', 11)
    pdf.set_text_color(27, 54, 93)
    pdf.cell(0, 7, '1. Official Submission Links', new_x='LMARGIN', new_y='NEXT')

    pdf.set_font('helvetica', 'B', 9)
    pdf.set_text_color(180, 40, 40)
    pdf.cell(0, 5, 'Demonstration Video Link (Google Drive):', new_x='LMARGIN', new_y='NEXT')
    pdf.set_font('helvetica', 'U', 8.5)
    pdf.set_text_color(30, 80, 180)
    pdf.cell(0, 5, 'https://drive.google.com/file/d/1RjGWZ38y6NRWB9XuY0VWC1I8HsutZUzg/view?usp=sharing', new_x='LMARGIN', new_y='NEXT')
    pdf.ln(2)

    pdf.set_font('helvetica', 'B', 9)
    pdf.set_text_color(180, 40, 40)
    pdf.cell(0, 5, 'GitHub Repository Link:', new_x='LMARGIN', new_y='NEXT')
    pdf.set_font('helvetica', 'U', 8.5)
    pdf.set_text_color(30, 80, 180)
    pdf.cell(0, 5, 'https://github.com/KaviduIsura/EuroSAT-Land-Use-Classification', new_x='LMARGIN', new_y='NEXT')
    pdf.ln(5)

    pdf.set_font('helvetica', 'B', 11)
    pdf.set_text_color(27, 54, 93)
    pdf.cell(0, 7, '2. Coursework 1 ZIP Submission Checklist', new_x='LMARGIN', new_y='NEXT')

    pdf.set_font('helvetica', '', 8.5)
    pdf.set_text_color(40, 40, 40)
    for it in items:
        pdf.multi_cell(0, 4.5, it)
        pdf.ln(1)

    for out_pdf in ['SUBMISSION_LINKS.pdf', 'eurosat-cw1/SUBMISSION_LINKS.pdf', 'CW2/SUBMISSION_LINKS.pdf']:
        pdf.output(out_pdf)
        print('Saved', out_pdf)

generate_links_docs()

