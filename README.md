# TSRS (Turkish Sustainability Reporting Standards) ESG Parser & Slide Automation Engine

An NLP-driven regulatory parsing and document automation engine that processes public sustainability reporting standards (**TSRS 1** & **TSRS 2** - Turkish equivalents of **IFRS S1** and **IFRS S2**) published by the **Public Oversight Authority of Turkey (Kamu Gözetimi Kurumu - KGK)**.

The engine extracts complex regulatory clauses, maps them semantically into modular compliance matrices in Excel, and automatically generates presentation-ready, high-fidelity corporate PowerPoint slide decks.

---

## 🏛️ Financial & Industry Context

Under new regulations, Turkish public companies (BIST equities) are mandated to file ESG disclosures aligned with **TSRS 1 (General Disclosures)** and **TSRS 2 (Climate-related Disclosures)**. Financial institutions, analysts, and rating agencies must process thousands of pages of these legal texts to audit firms, build ESG scores, and analyze sustainability risks.

This project solves this operational bottleneck by automating the extraction, indexing, mapping, and presentation generation of these Turkish ESG standards.

---

## 🛠️ Key Features & Engineering Modules

1. **PDF Text Extraction & Cleaning Pipeline (`extract_pdfs.py`):**
   - High-fidelity text extraction from official KGK PDF standards using `PyMuPDF` (fitz) and `pypdf`.
   - Customized regex cleaning routines to handle page numbering, headers, footers, and complex Turkish letter forms.

2. **Regex-Based Hierarchical Regulatory Parser (`chunk_tsrs.py`, `parse_articles_tsrs1.py`):**
   - Processes legal text into granular paragraphs and maps them into the four primary pillars of global sustainability disclosure:
     - **Governance (Yönetişim)**
     - **Strategy (Strateji)**
     - **Risk Management (Risk Yönetimi)**
     - **Metrics and Targets (Metrikler ve Hedefler)**

3. **Automated Multi-Sheet Excel Index Builder (`create_modular_excel.py`, `create_full_excel.py`):**
   - Generates beautifully structured, modular Excel files (e.g., `TSRS_Alt_Maddeli_Renkli_Mevzuat.xlsx`) with conditional formatting.
   - Provides compliance mapping and structural cross-reference matrices, enabling researchers to instantly locate specific articles and clauses.

4. **Dynamic PowerPoint Presentation Deck Generator (`create_pptx_base.py`, `build_full.py`):**
   - Automatically builds high-fidelity presentation slides (e.g., `Modul_1_Genel_Cerceve.pptx`) using `python-pptx`.
   - Enforces institutional design principles: dual-tone deep corporate blue color palette (`#1B3A4B`, `#2C5F7C`), clean modern typography, grid alignment, custom headers, and data tables.

---

## 🔒 Confidentiality & Excluded Assets

> [!IMPORTANT]
> **To protect institutional data confidentiality and comply with proprietary reporting policies, all generated output assets (`*.xlsx`, `*.pptx`, and sample presentation screenshots) are strictly excluded from this repository via `.gitignore`.**
> 
> Running the scripts locally on your machine will dynamically compile these structured assets on the fly.

---

## 📁 Project Structure

```text
├── TSRS_1_RAW.txt                               # Official public standard text (TSRS 1)
├── TSRS_2_RAW.txt                               # Official public standard text (TSRS 2)
├── extract_pdfs.py                              # PyMuPDF and PyPDF extraction routines
├── chunk_tsrs.py                                # Regulatory regex chunking logic
├── parse_articles_tsrs1.py                      # Parser logic for TSRS 1 standards
├── parse_articles_tsrs2.py                      # Parser logic for TSRS 2 standards
├── semantic_mapper.py                           # Categorizes parsed articles into the 4 ESG Pillars
├── create_modular_excel.py                      # Generates styled modular Excel outputs
├── create_pptx_base.py                          # Dynamic PowerPoint shape, grid, and slide builders
├── build_full.py                                # Aggregates modules and runs full slide compilation
├── requirements.txt                             # Python dependencies
├── .gitignore                                   # Strict asset exclusion configuration
└── README.md                                    # Professional documentation
```

---

## 🚀 Setup & Execution (Local Only)

### 1. Installation
Install the required system and Python dependencies:
```bash
pip install -r requirements.txt
```

### 2. Run PDF Extraction & Chunking
To extract and clean raw text from the official PDFs:
```bash
python extract_pdfs.py
python chunk_tsrs.py
```

### 3. Generate Styled Excel Compliance Index
To parse the articles and compile the color-coded compliance spreadsheet:
```bash
python create_modular_excel.py
python create_full_excel.py
```

### 4. Build Corporate PPTX Slide Decks
To run the automated slide generation pipeline and export the PowerPoint presentation:
```bash
python create_pptx_base.py
python build_full.py
```

---

## 📊 Sample Visual branding Guidelines

The PowerPoint slide generation engine automatically applies highly polished corporate layouts:
- **Primary Color:** Deep Teal Blue (`#1B3A4B`) - used for header banners, primary text, and structural accents.
- **Secondary Color:** Slate Blue (`#2C5F7C`) - used for subheadings and borders.
- **Backgrounds:** Off-white (`#F5F5F5`) and card-based containers to ensure optimal legibility.
- **Layouts:** Multi-column grids with strict padding to present legal requirements neatly.
