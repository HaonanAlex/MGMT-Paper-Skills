# End-to-End Demo: Management Mixed-Methods Study

This demo shows the intended product experience from raw research materials to paper-ready outputs.

## Research Question

How does visible managerial response during platform change affect employee trust and performance, and when does algorithmic explainability strengthen this relationship?

## Files

| Path | Purpose |
| --- | --- |
| `data/survey_demo.csv` | Small toy survey dataset for SPSS/Python smoke tests. |
| `data/interviews_demo.csv` | Toy interview coding export similar to NVivo/MAXQDA/ATLAS.ti CSV output. |
| `spss/survey_reliability_efa_regression.sps` | SPSS syntax for reliability, EFA, correlations, and regression. |
| `python/make_journal_figure.py` | Python script that renders a Management Science-style PDF figure. |
| `paper/results_section.md` | Draft results paragraph showing how quantitative and qualitative evidence connect. |

## Run the Demo

1. SPSS syntax, if SPSS CLI is installed:

```bash
python3 ../../mgmt-paper-spss/scripts/check_spss_cli.py --syntax spss/survey_reliability_efa_regression.sps
```

2. Python figure:

```bash
python3 python/make_journal_figure.py
```

3. Clean qualitative coding export:

```bash
python3 ../../mgmt-paper-qualitative/scripts/clean_caqdas_export.py \
  data/interviews_demo.csv \
  outputs/interviews_normalized.csv \
  --evidence-output outputs/evidence_table.csv
```

4. Use `mgmt-paper-mixed-methods/templates/joint_display.csv` to connect qualitative insight, quantitative operationalization, empirical result, and integrated inference.

## Interpretation

This demo is intentionally small. It verifies workflow shape, file handoffs, and reproducible outputs; it is not evidence for a real paper.

