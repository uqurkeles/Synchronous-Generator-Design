# 2.65 MVA Salient-Pole Synchronous Generator Design

This project is part of the ELK 516 Synchronous Machine Design course at Istanbul Technical University. The aim is to design a salient-pole synchronous generator using Boduroğlu's analytical design method and compare the analytical results with electromagnetic simulations.

## Rated Specifications

| Parameter | Value |
| --- | ---: |
| Apparent power | 2.65 MVA |
| Line voltage | 6.3 kV |
| Frequency | 50 Hz |
| Rated speed | 250 rpm |
| Number of poles | 24 |
| Power factor | 0.80 |

## Design Work

The analytical design covers machine dimensions, stator and rotor windings, magnetic circuits, excitation requirements, resistance and reactance calculations, losses, efficiency and cooling.

The project includes 197 indexed calculation records, Python-based parametric calculations and a preliminary coupled electrical and thermal model. Six A3 technical drawings were prepared and reviewed in AutoCAD.

## Electromagnetic Analysis

FEMM was used for magnetostatic analysis, mesh and boundary sensitivity studies, air-gap flux density analysis and the open-circuit characteristic (OCC).

ANSYS RMxprt was used to develop and compare a machine model. Two separate Maxwell models were then developed:

- [Maxwell Imported](Maxwell/Imported/README.md): A transient model transferred from RMxprt.
- [Maxwell Manual](Maxwell/Manual/README.md): An independently constructed full-machine magnetostatic model.

## Preliminary Results

| Parameter | FEMM | Maxwell Manual |
| --- | ---: | ---: |
| Interpolated excitation current for 6.3 kV fundamental EMF | 47.237 A | 47.590 A |

The recorded difference in fundamental air-gap flux density between the Maxwell Manual model and the FEMM baseline is 0.2281%. The initial FEMM voltage estimate was 7122.59 V, approximately 13.06% above the rated voltage at the original excitation point. The subsequent OCC studies were used to estimate the excitation current required for the rated voltage.

These are preliminary numerical results, not experimental measurements or final machine validation.

## Current Status

Based on the recorded roadmap update of 9 December 2026, the preliminary analytical design, CAD drawings, FEMM studies and independent Maxwell magnetostatic model are available. The imported Maxwell transient model has also been solved, but its initial operating point was above rated load.

Material B-H data, winding assumptions, local mesh and time-step convergence, rated-load operation, thermal and cooling performance, mechanical design and manufacturing verification remain open.

## Project Files

- [Design report](Documentation/Design_Report.qmd) (Turkish)
- [Roadmap](ROADMAP.md)
- [Analytical design](Analytical_Design)
- [Validation plan](Validation/VALIDATION_PLAN.md)
- [Project guidelines](PROJECT_GUIDELINES.md)
- [References](References/README.md)

The design report is maintained in Quarto and uses Typst for PDF output.

To preview the report:

```powershell
cd Documentation
quarto preview Design_Report.qmd --to typst
```
