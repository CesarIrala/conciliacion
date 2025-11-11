
from dataclasses import dataclass
from typing import Optional, Dict
import pandas as pd

@dataclass
class ResumenConciliacion:
    ingresos_df: pd.DataFrame
    egresos_df: pd.DataFrame
    cheques_pend_vista_df: pd.DataFrame
    cheques_pend_dif_df: pd.DataFrame
    cheques_no_reg_df: pd.DataFrame
    totales: Dict[str, float]
