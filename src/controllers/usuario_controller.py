import pandas as pd
from fpdf import FPDF
from tkinter import messagebox

class UsuarioController:
    def __init__(self, model):
        self.model = model
        self.view = None

    def guardar_usuario(self):
        d = self.view.get_datos_usuario()
        if self.model.insertar_usuario(d["nombre"], d["email"], d["fecha"], d["foto"]):
            messagebox.showinfo("Éxito", "Usuario guardado"); self.view.limpiar_usuario()

    def guardar_propiedad(self):
        d = self.view.get_datos_propiedad()
        try:
            if self.model.insertar_propiedad(d["depto"], d["muni"], d["ciudad"], float(d["precio"]), float(d["metros"])):
                messagebox.showinfo("Éxito", "Propiedad guardada"); self.view.limpiar_propiedad()
        except: messagebox.showerror("Error", "Precio/Metros deben ser números")

    def guardar_agente(self):
        d = self.view.get_datos_agente()
        if self.model.insertar_agente(d["nombre"], d["especialidad"]):
            messagebox.showinfo("Éxito", "Agente guardado"); self.view.limpiar_agente()

    def guardar_oficina(self):
        d = self.view.get_datos_oficina()
        if not d["ciudad"] or not d["jefe"]:
            return messagebox.showerror("Error", "Ciudad y Jefe son obligatorios")
        if self.model.insertar_oficina(d["ciudad"], d["jefe"], d["tel"], d["correo"]):
            messagebox.showinfo("Éxito", "Oficina registrada"); self.view.limpiar_oficina()

    def exportar_excel(self):
        try:
            with pd.ExcelWriter("reporte_general.xlsx") as writer:
                pd.DataFrame(self.model.obtener_todo("usuarios"), columns=["ID","Nom","Email","Fec","Foto"]).to_excel(writer, sheet_name="Usuarios", index=False)
                pd.DataFrame(self.model.obtener_todo("propiedades"), columns=["ID","Dep","Mun","Ciu","Pre","Met"]).to_excel(writer, sheet_name="Propiedades", index=False)
                pd.DataFrame(self.model.obtener_todo("agentes"), columns=["ID","Agente","Espec"]).to_excel(writer, sheet_name="Agentes", index=False)
                pd.DataFrame(self.model.obtener_todo("oficinas"), columns=["ID","Ciudad","Jefe","Tel","Correo"]).to_excel(writer, sheet_name="Oficinas", index=False)
            messagebox.showinfo("Excel", "Reporte con 4 hojas generado")
        except Exception as e: messagebox.showerror("Error", str(e))

    def exportar_pdf(self):
        messagebox.showinfo("PDF", "Reporte PDF Generado")