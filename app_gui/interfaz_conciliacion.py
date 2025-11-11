
import tkinter as tk
from tkinter import filedialog, messagebox
from ..dominio.conciliador import ConciliadorBancario

class App:
    def __init__(self, master):
        self.master = master
        master.title("Conciliacion Bancaria (OO)")
        frame = tk.Frame(master)
        frame.pack(padx=20, pady=20)

        tk.Label(frame, text="Saldo Inicial:").grid(row=0, column=0, sticky="e")
        self.entry_saldo = tk.Entry(frame, width=50); self.entry_saldo.grid(row=0, column=1)

        tk.Label(frame, text="Extracto Bancario:").grid(row=1, column=0, sticky="e")
        self.entry_extracto = tk.Entry(frame, width=50); self.entry_extracto.grid(row=1, column=1)
        tk.Button(frame, text="Seleccionar", command=lambda: self._sel(self.entry_extracto)).grid(row=1, column=2)

        tk.Label(frame, text="Cheques Emitidos (Vista):").grid(row=2, column=0, sticky="e")
        self.entry_vista = tk.Entry(frame, width=50); self.entry_vista.grid(row=2, column=1)
        tk.Button(frame, text="Seleccionar", command=lambda: self._sel(self.entry_vista)).grid(row=2, column=2)

        tk.Label(frame, text="Cheques Diferidos:").grid(row=3, column=0, sticky="e")
        self.entry_dif = tk.Entry(frame, width=50); self.entry_dif.grid(row=3, column=1)
        tk.Button(frame, text="Seleccionar", command=lambda: self._sel(self.entry_dif)).grid(row=3, column=2)

        tk.Label(frame, text="Salida (Excel):").grid(row=4, column=0, sticky="e")
        self.entry_out = tk.Entry(frame, width=50); self.entry_out.grid(row=4, column=1)
        tk.Button(frame, text="Guardar como", command=self._save).grid(row=4, column=2)

        tk.Button(frame, text="Generar", command=self._generar).grid(row=5, column=1, pady=10)

    def _sel(self, entry):
        path = filedialog.askopenfilename()
        if path: entry.delete(0, tk.END); entry.insert(0, path)

    def _save(self):
        path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel", "*.xlsx")])
        if path: self.entry_out.delete(0, tk.END); self.entry_out.insert(0, path)

    def _generar(self):
        try:
            saldo = float(self.entry_saldo.get())
            conciliador = ConciliadorBancario()
            conciliador.generar_excel(
                saldo,
                self.entry_extracto.get(),
                self.entry_vista.get(),
                self.entry_dif.get(),
                self.entry_out.get()
            )
            messagebox.showinfo("Listo", "Reporte generado correctamente.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

def main():
    root = tk.Tk()
    App(root)
    root.mainloop()

if __name__ == "__main__":
    main()
