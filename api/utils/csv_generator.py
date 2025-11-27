import pandas as pd
from typing import List, Dict

def generate_csv(job_rates: List[Dict[str, float]], file_name: str) -> str:
    df = pd.DataFrame(job_rates)
    df.to_csv(file_name, index=False)
    return file_name