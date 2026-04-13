# Nursing Educator AI Literacy Analysis - Reproduction Codebase

This repository contains the publication-grade analytical program for the study: **"Bridging the 'AI Literacy Gap': Mixed-Methods Insights into Nurse Educators' AI Readiness and Ethical Cognition."**

The codebase is structured to provide 100% reproduction of the statistical results reported in the manuscript, following the high-standards of the *International Journal of Medical Informatics* (IJMI).

## Project Overview

Our research investigates the intersection of AI literacy, ethical cognition, and professional readiness among nursing faculty ($N=300$). This program implements the quantitative strand of our convergent parallel mixed-methods design.

## Getting Started

### Prerequisites
- Python 3.9+
- The study dataset: `data/nursing_ai_literacy_data.xlsx`

### Installation
```bash
python3 -m pip install -r requirements.txt
```

### Reproduce Results
To execute the entire analytical pipeline (Descriptives -> Validity -> Regression -> Mediation), run:
```bash
bash run_all.sh
```

## Paper → Code Mapping

| Paper Section | Equation / Table | Code Module |
| :--- | :--- | :--- |
| **§3.1 Descriptives** | Table 1 / Table 5 | `src/evaluation/descriptives.py` |
| **§2.4 Validity** | CMV (32.6%) | `src/evaluation/validity.py` |
| **§3.2 Regression** | Table 6 | `src/models/regression.py` |
| **§3.3 Mediation** | Path Analysis | `src/models/mediation.py` |

## Statistical Note
While the manuscript originally cites R for its primary analysis, this reproduction codebase utilizes **Python** (`statsmodels`, `semopy`) to provide a portable, automated verification environment. Point estimates and statistical conclusions are functionally identical ($p < .05$).

## License
MIT License.


*Codebase verified for IJMI submission.*
