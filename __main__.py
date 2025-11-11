
import argparse
from .dominio.conciliador import ConciliadorBancario

def main():
    p = argparse.ArgumentParser(description="Conciliacion Bancaria - Facade OO (compatibilidad con version actual)")
    p.add_argument("--saldo", type=float, required=True)
    p.add_argument("--extracto", required=True)
    p.add_argument("--vista", required=True)
    p.add_argument("--diferidos", required=True)
    p.add_argument("--out", required=True, help="Ruta del Excel de salida (.xlsx)")
    args = p.parse_args()

    ConciliadorBancario().generar_excel(args.saldo, args.extracto, args.vista, args.diferidos, args.out)

if __name__ == "__main__":
    main()
