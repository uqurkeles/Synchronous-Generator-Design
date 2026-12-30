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

The full-machine 360° Maxwell 2D magnetostatic model was built independently from the analytical design. The model includes no-load field analysis, air-gap flux density, spatial harmonics and a 10-point open-circuit characteristic. At 56.78146 A excitation, the fundamental line EMF estimate is 7106.35 V, 12.80% above the target. Linear interpolation gives 47.59 A for 6.3 kV.

Before reproducing the reference solution, disable the later 0.5 mm `airgap` mesh operation. Keep the physical 5 mm air gap and the sampling circle. See the [data and reproduction notes](Maxwell/Manual/Results/README.md).

## Static Rotor Eccentricity

The rotor was translated by 0–2 mm at fixed excitation. The computed unbalanced magnetic pull reaches 100.124 kN at 2 mm, with a secant magnetic force gradient of 50.062 kN/mm. This is a no-load magnetostatic preliminary analysis, not a bearing-load or safety assessment.

## Project Files

- [Design report v0.83 (PDF)](Documentation/Design_Report.pdf) and [Quarto source](Documentation/Design_Report.qmd) (Turkish)
- [Analytical design](Analytical_Design)
- [AutoCAD drawings](AutoCAD)
- [Maxwell model and analysis](Maxwell)
- [Rotor eccentricity](Maxwell/Eccentricity)
- [Roadmap](ROADMAP.md)
- [Validation plan](Validation/VALIDATION_PLAN.md)

Rated-load and physical material, thermal and mechanical validation remain open.

Build instructions: [Documentation](Documentation/README.md).
