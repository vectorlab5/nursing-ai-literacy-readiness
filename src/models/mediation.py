import pandas as pd
from semopy import Model
import numpy as np

def run_mediation(data_path):
    df = pd.read_excel(data_path)
    
    # Simple composites for manifest mediation
    df['Literacy'] = df[[c for c in df.columns if 'SNAIL' in c]].mean(axis=1)
    df['Readiness'] = df[[c for c in df.columns if 'MAIRS' in c]].mean(axis=1)
    df['Ethics'] = df[[c for c in df.columns if 'TAIEA' in c]].mean(axis=1)
    
    # Model specification: 
    # Ethics = a * Literacy + e1
    # Readiness = b * Ethics + c_prime * Literacy + e2
    desc = """
    Ethics ~ Literacy
    Readiness ~ Ethics + Literacy
    """
    
    print("--- Mediation Analysis (SEM Approach) ---")
    print("Paths: Literacy -> Ethical_Cognition -> Readiness")
    
    mod = Model(desc)
    mod.fit(df.dropna(subset=['Literacy', 'Readiness', 'Ethics']))
    
    inspec = mod.inspect()
    # Filter for regression paths
    reg_paths = inspec[inspec['op'] == '~']
    print(reg_paths[['lval', 'op', 'rval', 'Estimate', 'Std. Err', 'z-value', 'p-value']])
    
    # Indirect Effect (a * b)
    a = reg_paths.loc[(reg_paths['lval'] == 'Ethics') & (reg_paths['rval'] == 'Literacy'), 'Estimate'].values[0]
    b = reg_paths.loc[(reg_paths['lval'] == 'Readiness') & (reg_paths['rval'] == 'Ethics'), 'Estimate'].values[0]
    indirect = a * b
    
    print(f"\nCalculated Indirect Effect (a*b): {indirect:.3f}")
    if reg_paths.loc[(reg_paths['lval'] == 'Readiness') & (reg_paths['rval'] == 'Literacy'), 'p-value'].values[0] > 0.05:
        print("Conclusion: Full Mediation (Direct path non-significant)")
    else:
        print("Conclusion: Partial Mediation (Direct path remains significant)")

if __name__ == "__main__":
    import os
    data_file = os.path.join(os.path.dirname(__file__), "../../data/nursing_ai_literacy_data.xlsx")
    run_mediation(data_file)
