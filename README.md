# 2.65 MVA Salient-Pole Synchronous Generator

Computer-aided design of a three-phase synchronous generator for ELK 516 at Istanbul Technical University. The design follows Turgut Boduroğlu's analytical machine sizing method, followed by CAD and electromagnetic validation.

| Rating | Value |
|---|---:|
| Apparent power | 2.65 MVA |
| Line voltage | 6.3 kV |
| Frequency | 50 Hz |
| Speed | 250 rpm |
| Poles | 24 |
| Power factor | 0.80 |

This is a work in progress. The current revision documents recovered analytical calculations and provisional decisions. No new CAD or FEM model has been validated in this repository.

## Report

The living report is [Documentation/Design_Report.qmd](Documentation/Design_Report.qmd). From the repository root:

```powershell
cd Documentation
quarto preview Design_Report.qmd --to typst
# or generate a PDF
quarto render Design_Report.qmd --to typst
```

## Structure

- `Analytical_Design`: source register and future calculation scripts.
- `AutoCAD`, `RMxprt`, `FEMM`, `Maxwell`: design and validation models, to be added.
- `Pyleecan`, `Motor-CAD`: later parametric and thermal studies.
- `Documentation`: engineering report and figures.
- `Validation`: comparison results and unresolved verification tasks.

See [ROADMAP.md](ROADMAP.md) and [PROJECT_GUIDELINES.md](PROJECT_GUIDELINES.md).
