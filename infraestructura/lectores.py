
import pandas as pd
from typing import Optional
try:
    from .._legacy.conciliacion_bancaria import leer_extracto as _leer_extracto, leer_cheques_vista as _leer_cheques_vista, leer_cheques_diferidos as _leer_cheques_diferidos
except Exception as e:
    _leer_extracto = _leer_cheques_vista = _leer_cheques_diferidos = None

class ExtractoReader:
    def leer(self, path: str) -> pd.DataFrame:
        if _leer_extracto is None:
            raise RuntimeError("Modulo conciliacion_bancaria no disponible.")
        return _leer_extracto(path)

class ChequesVistaReader:
    def leer(self, path: str) -> pd.DataFrame:
        if _leer_cheques_vista is None:
            raise RuntimeError("Modulo conciliacion_bancaria no disponible.")
        return _leer_cheques_vista(path)

class ChequesDiferidosReader:
    def leer(self, path: str) -> pd.DataFrame:
        if _leer_cheques_diferidos is None:
            raise RuntimeError("Modulo conciliacion_bancaria no disponible.")
        return _leer_cheques_diferidos(path)
