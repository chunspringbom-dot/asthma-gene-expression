# Airway SERPINB2 and asthma control
The primary analysis uses one record per included sample. GSE89809 contributed 38 asthma brushing samples with unique subject IDs. GSE143303 contributed 42 severe asthma biopsy records with numeric ACQ. Correlations use within-cohort ranks. Intervals use 10,000 paired bootstrap draws. The severe brushing subset is included in the full cohort. See summary.csv, patients.csv and serpin.png.

## Sensitivity analysis
We matched GEO sample IDs to the matrix characteristics. In GSE89809, recorded ICS dose above zero gave rho −0.56 (25), dose zero +0.35 (13), and OCS dose zero −0.45 (35). The OCS restriction overlaps the ICS groups. All 13 zero-ICS cases were labeled mild. Associations within strata cannot isolate drug effects. The biopsy metadata supported phenotype strata rather than equivalent treatment strata. Rho was +0.23 in eosinophilic (20), +0.39 in paucigranulocytic (15) and +0.50 in neutrophilic asthma (7). These small groups yield imprecise exploratory estimates. Blank fields in clinical.csv indicate unavailable information. ACQ versions have not been harmonized.

## Reproduce
Use Python with NumPy, SciPy and Matplotlib. Download the compressed series matrices for [GSE89809](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE89809) and [GSE143303](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143303), the GPL13158 family SOFT file and GPL10558 GEO annotation. Run in this directory with the four downloaded paths as shown.

    python serpin_analysis.py MATRIX89809 GPL13158_SOFT MATRIX143303 GPL10558_ANNOT
    python treatment.py MATRIX89809 MATRIX143303

The student selected the research direction. Tables, code and statistical calculations were generated with AI assistance.
