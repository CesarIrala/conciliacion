
try:
    from .._legacy.conciliacion_bancaria import clasificar_ingreso as _clasificar_ingreso, clasificar_egreso as _clasificar_egreso
except Exception:
    _clasificar_ingreso = _clasificar_egreso = None

class ClasificadorIngresos:
    def clasificar(self, desc: str) -> str:
        if _clasificar_ingreso is None:
            raise RuntimeError("Modulo conciliacion_bancaria no disponible.")
        return _clasificar_ingreso(desc)

class ClasificadorEgresos:
    def clasificar(self, desc: str) -> str:
        if _clasificar_egreso is None:
            raise RuntimeError("Modulo conciliacion_bancaria no disponible.")
        return _clasificar_egreso(desc)
