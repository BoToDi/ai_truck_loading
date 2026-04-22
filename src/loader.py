import pandas as pd 
 
def calculate_total_weight(file_path): 
    df = pd.read_csv(file_path) 
    return df['weight_kg'].sum() 
