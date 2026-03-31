import re
import pandas as pd
from fpdf import FPDF
from tkinter import messagebox

class UsuarioController:
    def __init__(self, model):
        self.model = model
        self.view = None

    def guardar_usuario(self):
        d = self.view.get_datos_usuario()
        # VALIDACIÓN: Campos vacíos
        if not d["nombre"] or not d["email"]:
            return messagebox.showerror("Error", "Nombre y Email son obligatorios")
        
        # VALIDACIÓN: Formato de correo (Regex)
        if not re.match(r"[^@]+@[^@]+\.[^@]+", d["email"]):
            return messagebox.showerror("Error", "El formato del correo es inválido")
            
        if self.model.insertar_usuario(d["nombre"], d["email"], d["fecha"], d["foto"]):
            messagebox.showinfo("Éxito", "Usuario guardado"); self.view.limpiar_usuario()

    def guardar_propiedad(self):
        d = self.view.get_datos_propiedad()
        try:
            # VALIDACIÓN: Numérica (Ya la tenías bien)
            if self.model.insertar_propiedad(d["depto"], d["muni"], d["ciudad"], float(d["precio"]), float(d["metros"])):
                messagebox.showinfo("Éxito", "Propiedad guardada"); self.view.limpiar_propiedad()
        except: messagebox.showerror("Error", "Precio y Metros deben ser números")

    def guardar_agente(self):
        d = self.view.get_datos_agente()
        # VALIDACIÓN: Campos vacíos
        if not d["nombre"] or not d["especialidad"]:
            return messagebox.showerror("Error", "Nombre y Especialidad son obligatorios")
            
        if self.model.insertar_agente(d["nombre"], d["especialidad"]):
            messagebox.showinfo("Éxito", "Agente guardado"); self.view.limpiar_agente()

    def guardar_oficina(self):
        d = self.view.get_datos_oficina()
        if not d["ciudad"] or not d["jefe"] or not d["tel"]:
            return messagebox.showerror("Error", "Ciudad, Jefe y Teléfono son obligatorios")
            
        if self.model.insertar_oficina(d["ciudad"], d["jefe"], d["tel"], d["correo"]):
            messagebox.showinfo("Éxito", "Oficina registrada"); self.view.limpiar_oficina()

    def exportar_excel(self):
        try:
            with pd.ExcelWriter("reporte_general.xlsx") as writer:
                pd.DataFrame(self.model.obtener_todo("usuarios"), columns=["ID","Nom","Email","Fec","Foto"]).to_excel(writer, sheet_name="Usuarios", index=False)
                pd.DataFrame(self.model.obtener_todo("propiedades"), columns=["ID","Dep","Mun","Ciu","Pre","Met"]).to_excel(writer, sheet_name="Propiedades", index=False)
                pd.DataFrame(self.model.obtener_todo("agentes"), columns=["ID","Agente","Espec"]).to_excel(writer, sheet_name="Agentes", index=False)
                pd.DataFrame(self.model.obtener_todo("oficinas"), columns=["ID","Ciudad","Jefe","Tel","Correo"]).to_excel(writer, sheet_name="Oficinas", index=False)
            messagebox.showinfo("Excel", "Reporte con 4 hojas generado con éxito")
        except Exception as e: messagebox.showerror("Error", f"No se pudo generar el Excel: {e}")

    def exportar_pdf(self):
        # Implementación básica para que el archivo PDF se cree realmente
        try:
            datos = self.model.obtener_todo("propiedades")
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", 'B', 16)
            pdf.cell(190, 10, "Reporte de Propiedades Inmobiliarias", ln=True, align='C')
            pdf.set_font("Arial", size=10)
            for p in datos:
                pdf.cell(190, 10, f"ID: {p[0]} | Ciudad: {p[3]} | Precio: ${p[4]}", border=1, ln=True)
            pdf.output("reporte_propiedades.pdf")
            messagebox.showinfo("PDF", "Reporte 'reporte_propiedades.pdf' generado con éxito")
        except Exception as e: messagebox.showerror("Error", f"Error al crear PDF: {e}")
