#!/bin/bash
# Reproduce ALL study results for "Bridging the AI Literacy Gap"
# following implementation.md guidelines.

set -e

echo "=========================================================="
echo "   NURSING AI LITERACY STUDY: ANALYTICAL REPRODUCTION    "
echo "=========================================================="

echo -e "\n1. STAGE ONE: DESCRIPTIVES AND RELIABILITY"
python3 src/evaluation/descriptives.py

echo -e "\n2. STAGE TWO: STATISTICAL VALIDITY (CMV)"
python3 src/evaluation/validity.py

echo -e "\n3. STAGE THREE: HIERARCHICAL REGRESSION (TABLE 6)"
python3 src/models/regression.py

echo -e "\n4. STAGE FOUR: MEDIATION ANALYSIS (SEM)"
python3 src/models/mediation.py

echo -e "\n=========================================================="
echo "   REPRODUCTION COMPLETED: ANALYZE OUTPUTS IN CONSOLE    "
echo "=========================================================="
