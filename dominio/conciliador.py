
from typing import Optional
from .modelos import ResumenConciliacion
from ..infraestructura.lectores import ExtractoReader, ChequesVistaReader, ChequesDiferidosReader
from .clasificadores import ClasificadorIngresos, ClasificadorEgresos
try:
    from .._legacy.conciliacion_bancaria import generar_excel_conciliacion as _generar_excel_conciliacion
except Exception:
    _generar_excel_conciliacion = None

class ConciliadorBancario:
    def __init__(self,
                 lector_extracto: Optional[ExtractoReader]=None,
                 lector_vista: Optional[ChequesVistaReader]=None,
                 lector_diferido: Optional[ChequesDiferidosReader]=None,
                 clf_ingresos: Optional[ClasificadorIngresos]=None,
                 clf_egresos: Optional[ClasificadorEgresos]=None):
        self.le = lector_extracto or ExtractoReader()
        self.lv = lector_vista or ChequesVistaReader()
        self.ld = lector_diferido or ChequesDiferidosReader()
        self.ci = clf_ingresos or ClasificadorIngresos()
        self.ce = clf_egresos or ClasificadorEgresos()

    def generar_excel(self, saldo_inicial: float, extracto_path: str, vista_path: str, diferidos_path: str, salida_excel: str) -> None:
        if _generar_excel_conciliacion is None:
            raise RuntimeError("Modulo conciliacion_bancaria no disponible.")
        _generar_excel_conciliacion(saldo_inicial, extracto_path, vista_path, diferidos_path, salida_excel)

    def conciliar(self, saldo_inicial: float, extracto_path: str, vista_path: str, diferidos_path: str) -> ResumenConciliacion:
        raise NotImplementedError("Proximo paso: construir ResumenConciliacion sin escribir Excel.")
