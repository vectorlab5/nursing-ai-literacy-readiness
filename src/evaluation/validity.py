import pandas as pd
import numpy as np
from sklearn.decomposition import FactorAnalysis
from sklearn.preprocessing import StandardScaler

def run_validity_tests(data_path):
    df = pd.read_excel(data_path)
    
    # 1. Harmon's Single Factor Test for Common Method Variance (CMV)
    # Target all SNAIL and MAIRS items
    item_cols = [c for c in df.columns if 'SNAIL' in c or 'MAIRS' in c]
    subset = df[item_cols].dropna()
    
    # Standardize
    X = StandardScaler().fit_transform(subset)
    
    # Factor Analysis (Single factor)
    fa = FactorAnalysis(n_components=1)
    fa.fit(X)
    
    # Calculate variance explained by first factor
    # In scikit-learn FactorAnalysis, we compute the ratio of 
    # the sum of squared loadings to the total number of items
    loadings = fa.components_
    variance_explained = np.sum(loadings**2) / len(item_cols) * 100
    
    print("--- Harmon's Single Factor Test (CMV) ---")
    print(f"Items included         : {len(item_cols)}")
    print(f"Variance explained by Factor 1: {variance_explained:.2f}%")
    print(f"Threshold (Upper Limit): 50.00%")
    if variance_explained < 50:
        print("Verdict: CMV is not a significant concern (Pass)")
    else:
        print("Verdict: POTENTIAL CMV BIAS DETECTED (Fail)")

if __name__ == "__main__":
    import os
    data_file = os.path.join(os.path.dirname(__file__), "../../data/nursing_ai_literacy_data.xlsx")
    run_validity_tests(data_file)
