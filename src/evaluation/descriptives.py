import pandas as pd
import numpy as np
from scipy import stats

def cronbach_alpha(df):
    df_corr = df.corr()
    N = df.shape[1]
    rs = []
    for i, col in enumerate(df.columns):
        for j, col2 in enumerate(df.columns):
            if i > j:
                rs.append(df_corr.loc[col, col2])
    r_mean = np.mean(rs)
    return (N * r_mean) / (1 + (N - 1) * r_mean)

def run_descriptives(data_path):
    df = pd.read_excel(data_path)
    
    # Define Scale Map
    scales = {
        'SNAIL_Technical': [f'SNAIL_TECH_{i}' for i in range(1, 9)],
        'SNAIL_Critical': [f'SNAIL_CRIT_{i}' for i in range(1, 9)],
        'SNAIL_Practical': [f'SNAIL_PRAC_{i}' for i in range(1, 9)],
        'MAIRS_Readiness': [f'MAIRS_{i}' for i in range(1, 23)],
        'Ethical_Cognition': [f'TAIEA_{i}' for i in range(1, 16)],
        'AI_Anxiety': [f'ANX_{i}' for i in range(1, 11)],
        'Institutional_Support': [f'SUP_{i}' for i in range(1, 9)]
    }
    
    # Composite scores (handling missingness with mean)
    for name, items in scales.items():
        # Only use items that are in the dataframe
        valid_items = [i for i in items if i in df.columns]
        df[name] = df[valid_items].mean(axis=1)
    
    # 1. Reliability (Alpha)
    print("--- Instrument Reliability (Cronbach's Alpha) ---")
    for name, items in scales.items():
        valid_items = [i for i in items if i in df.columns]
        alpha = cronbach_alpha(df[valid_items].dropna())
        print(f"{name:25}: α = {alpha:.3f}")
        
    # 2. Descriptives (Table 1 & Results)
    print("\n--- Descriptive Statistics ---")
    desc_cols = ['Age', 'Experience_Years', 'Training_Hours'] + list(scales.keys())
    desc_stats = df[desc_cols].describe().loc[['mean', 'std', 'min', 'max']]
    print(desc_stats.transpose())
    
    # 3. Correlation Matrix (Table 5)
    print("\n--- Pearson Correlation Matrix (Table 5) ---")
    corr_targets = ['SNAIL_Technical', 'SNAIL_Critical', 'SNAIL_Practical', 
                    'MAIRS_Readiness', 'Ethical_Cognition', 'AI_Anxiety', 'Institutional_Support']
    # Total Literacy
    df['AI_Literacy_Total'] = df[['SNAIL_Technical', 'SNAIL_Critical', 'SNAIL_Practical']].mean(axis=1)
    
    final_corr_cols = ['AI_Literacy_Total', 'MAIRS_Readiness', 'Ethical_Cognition', 'AI_Anxiety', 'Institutional_Support']
    print(df[final_corr_cols].corr().round(2))

if __name__ == "__main__":
    import os
    data_file = os.path.join(os.path.dirname(__file__), "../../data/nursing_ai_literacy_data.xlsx")
    run_descriptives(data_file)
