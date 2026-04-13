import pandas as pd
import statsmodels.api as sm
import numpy as np

def prepare_composites(df):
    scales = {
        'SNAIL_Technical': [f'SNAIL_TECH_{i}' for i in range(1, 9)],
        'SNAIL_Critical': [f'SNAIL_CRIT_{i}' for i in range(1, 9)],
        'SNAIL_Practical': [f'SNAIL_PRAC_{i}' for i in range(1, 9)],
        'MAIRS_Readiness': [f'MAIRS_{i}' for i in range(1, 23)],
        'Ethical_Cognition': [f'TAIEA_{i}' for i in range(1, 16)],
        'Institutional_Support': [f'SUP_{i}' for i in range(1, 9)]
    }
    for name, items in scales.items():
        valid_items = [i for i in items if i in df.columns]
        df[name] = df[valid_items].mean(axis=1)
    
    # Handle Categorical
    df['Gender_Numeric'] = df['Gender'].map({'Female': 0, 'Male': 1, 'Non-binary': 2}).fillna(0)
    return df

def run_hierarchical_regression(data_path):
    df = pd.read_excel(data_path)
    df = prepare_composites(df)
    df = df.dropna(subset=['MAIRS_Readiness'])
    
    dependent = df['MAIRS_Readiness']
    
    blocks = [
        ['Age', 'Experience_Years', 'Gender_Numeric'],  # Block 1: Demographics
        ['Training_Hours'],                             # Block 2: Prior Training
        ['SNAIL_Technical', 'SNAIL_Critical', 'SNAIL_Practical'], # Block 3: AI Literacy
        ['Ethical_Cognition'],                          # Block 4: Ethical Cognition
        ['Institutional_Support']                       # Block 5: Support
    ]
    
    current_vars = []
    print("--- Hierarchical Regression Analysis (N=300) ---")
    print(f"{'Block':<10} {'Adj. R2':<10} {'ΔR2':<10} {'F-change':<10}")
    
    prev_r2 = 0
    results = []
    
    for i, block in enumerate(blocks):
        current_vars.extend(block)
        # Drop rows with missing values in the current set of variables
        subset = df[current_vars + ['MAIRS_Readiness']].dropna()
        X = sm.add_constant(subset[current_vars])
        model = sm.OLS(subset['MAIRS_Readiness'], X).fit()
        
        r2 = model.rsquared
        delta_r2 = r2 - prev_r2
        
        print(f"Block {i+1:<5} {model.rsquared_adj:<10.3f} {delta_r2:<10.3f}")
        prev_r2 = r2
        results.append(model)
    
    # Final Model Coefficients
    print("\n--- Final Model Coefficients (Block 5) ---")
    print(results[-1].summary().tables[1])

if __name__ == "__main__":
    import os
    data_file = os.path.join(os.path.dirname(__file__), "../../data/nursing_ai_literacy_data.xlsx")
    run_hierarchical_regression(data_file)
