import tkinter as tk
from tkinter import ttk, messagebox

class AppVisitas(tk.Tk):
    def __init__(self, servicio):
        super().__init__()
        self.servicio = servicio
        self.title("Gestión de Visitantes - Oficina IT")
        self.geometry("600x450")
        self._configurar_ui()

    def _configurar_ui(self): # --- Formulario ---
        frame_form = tk.LabelFrame(self, text="Registro de Visitante", padx=10, pady=10)
        frame_form.pack(fill="x", padx=20, pady=10)

        tk.Label(frame_form, text="Cédula:").grid(row=0, column=0, sticky="w")
        self.ent_cedula = tk.Entry(frame_form)
        self.ent_cedula.grid(row=0, column=1, pady=5, padx=5)

        tk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky="w")
        self.ent_nombre = tk.Entry(frame_form)
        self.ent_nombre.grid(row=1, column=1, pady=5, padx=5)

        tk.Label(frame_form, text="Motivo:").grid(row=2, column=0, sticky="w")
        self.ent_motivo = tk.Entry(frame_form)
        self.ent_motivo.grid(row=2, column=1, pady=5, padx=5)

        # --- Botones ---
        frame_btn = tk.Frame(self)
        frame_btn.pack(pady=10)

        tk.Button(frame_btn, text="Registrar", command=self._registrar, bg="#4CAF50", fg="white").pack(side="left", padx=5)
        tk.Button(frame_btn, text="Eliminar", command=self._eliminar, bg="#f44336", fg="white").pack(side="left", padx=5)
        tk.Button(frame_btn, text="Limpiar", command=self._limpiar_campos).pack(side="left", padx=5)

        # --- Tabla (Treeview) ---
        self.tabla = ttk.Treeview(self, columns=("cedula", "nombre", "motivo"), show="headings")
        self.tabla.heading("cedula", text="Cédula")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("motivo", text="Motivo")
        self.tabla.pack(fill="both", expand=True, padx=20, pady=10)

    def _registrar(self):
        c, n, m = self.ent_cedula.get(), self.ent_nombre.get(), self.ent_motivo.get()
        if not c or not n or not m:
            messagebox.showwarning("Atención", "Todos los campos son obligatorios")
            return
        
        self.servicio.registrar_visitante(c, n, m)
        messagebox.showinfo("Éxito", f"Visitante {n} registrado.")
        self._actualizar_tabla()
        self._limpiar_campos()

    def _eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Error", "Seleccione un registro para eliminar")
            return
        
        item = self.tabla.item(seleccion)
        cedula = item['values'][0]
        
        if self.servicio.eliminar_visitante(str(cedula)):
            messagebox.showinfo("Eliminado", "Registro borrado correctamente")
            self._actualizar_tabla()

    def _actualizar_tabla(self):
        for i in self.tabla.get_children():
            self.tabla.delete(i)
        for v in self.servicio.obtener_todos():
            self.tabla.insert("", "end", values=(v.cedula, v.nombre, v.motivo))

    def _limpiar_campos(self):
        self.ent_cedula.delete(0, tk.END)
        self.ent_nombre.delete(0, tk.END)
        self.ent_motivo.delete(0, tk.END)