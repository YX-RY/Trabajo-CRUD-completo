import tkinter as tk
from tkinter import ttk, filedialog
from tkcalendar import DateEntry
from PIL import Image, ImageTk

class FormularioView(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.pack(expand=True, fill="both")
        
        # --- Reportes Globales ---
        f_rep = tk.LabelFrame(self, text=" Reportes del Sistema ", font=("Arial", 10, "bold"))
        f_rep.pack(side="bottom", fill="x", padx=10, pady=10)
        tk.Button(f_rep, text="Exportar Todo a Excel", bg="#27ae60", fg="white", command=self.controller.exportar_excel).pack(side="left", expand=True, fill="x", padx=5, pady=5)
        tk.Button(f_rep, text="Generar PDF", bg="#e74c3c", fg="white", command=self.controller.exportar_pdf).pack(side="left", expand=True, fill="x", padx=5, pady=5)

        self.nb = ttk.Notebook(self)
        self.nb.pack(side="top", expand=True, fill="both", padx=10, pady=5)

        self.t1 = ttk.Frame(self.nb); self.nb.add(self.t1, text=" Usuarios ")
        self.t2 = ttk.Frame(self.nb); self.nb.add(self.t2, text=" Propiedades ")
        self.t3 = ttk.Frame(self.nb); self.nb.add(self.t3, text=" Agentes ")
        self.t4 = ttk.Frame(self.nb); self.nb.add(self.t4, text=" Oficinas ")
        
        self.setup_usuarios()
        self.setup_propiedades()
        self.setup_agentes()
        self.setup_oficinas()

    def setup_usuarios(self):
        c = tk.Frame(self.t1); c.pack(pady=10)
        # TÍTULO
        tk.Label(c, text="REGISTRO DE NUEVOS USUARIOS", font=("Arial", 12, "bold"), fg="#2c3e50").pack(pady=(0, 15))
        
        tk.Label(c, text="Nombre:").pack(); self.ent_nom = tk.Entry(c, width=30); self.ent_nom.pack()
        tk.Label(c, text="Email:").pack(); self.ent_em = tk.Entry(c, width=30); self.ent_em.pack()
        tk.Label(c, text="Fecha de Nacimiento:").pack()
        self.cal = DateEntry(c, width=27); self.cal.pack(pady=5)
        self.lbl_img = tk.Label(c, text="Sin foto", bg="#eee", width=12, height=5); self.lbl_img.pack(pady=5)
        tk.Button(c, text="Agregar Foto", command=self.cargar_img).pack()
        tk.Button(c, text="GUARDAR USUARIO", bg="#2ecc71", fg="white", font=("Arial", 10, "bold"), command=self.controller.guardar_usuario).pack(pady=15)

    def setup_propiedades(self):
        c = tk.Frame(self.t2); c.pack(pady=10)
        # TÍTULO
        tk.Label(c, text="GESTIÓN DE PROPIEDADES INMOBILIARIAS", font=("Arial", 12, "bold"), fg="#2c3e50").pack(pady=(0, 15))
        
        self.p_e = {}
        for l, k in [("Departamento","d"),("Municipio","m"),("Ciudad","c"),("Precio ($)","p"),("Metraje (m2)","mt")]:
            tk.Label(c, text=l).pack(); e = tk.Entry(c, width=30); e.pack(); self.p_e[k]=e
        tk.Button(c, text="REGISTRAR PROPIEDAD", bg="#3498db", fg="white", font=("Arial", 10, "bold"), command=self.controller.guardar_propiedad).pack(pady=15)

    def setup_agentes(self):
        c = tk.Frame(self.t3); c.pack(pady=20)
        # TÍTULO
        tk.Label(c, text="REGISTRO DE AGENTES DE VENTAS", font=("Arial", 12, "bold"), fg="#2c3e50").pack(pady=(0, 15))
        
        tk.Label(c, text="Nombre del Agente:").pack(); self.e_ag_n = tk.Entry(c, width=30); self.e_ag_n.pack()
        tk.Label(c, text="Especialidad de Venta:").pack(); self.cb_es = ttk.Combobox(c, values=["Casas","Apartamentos","Terrenos","Locales"], width=27); self.cb_es.pack(pady=5)
        tk.Button(c, text="GUARDAR AGENTE", bg="#9b59b6", fg="white", font=("Arial", 10, "bold"), command=self.controller.guardar_agente).pack(pady=15)

    def setup_oficinas(self):
        c = tk.Frame(self.t4); c.pack(pady=20)
        # TÍTULO
        tk.Label(c, text="INFORMACIÓN DE OFICINAS REGIONALES", font=("Arial", 12, "bold"), fg="#2c3e50").pack(pady=(0, 15))
        
        tk.Label(c, text="Ciudad de la Oficina:").pack()
        self.e_of_ciu = tk.Entry(c, width=35); self.e_of_ciu.pack(pady=2)
        tk.Label(c, text="Nombre del Jefe Inmediato:").pack()
        self.e_of_jefe = tk.Entry(c, width=35); self.e_of_jefe.pack(pady=2)
        tk.Label(c, text="Número de Contacto:").pack()
        self.e_of_tel = tk.Entry(c, width=35); self.e_of_tel.pack(pady=2)
        tk.Label(c, text="Correo Electrónico:").pack()
        self.e_of_cor = tk.Entry(c, width=35); self.e_of_cor.pack(pady=2)
        
        tk.Button(c, text="REGISTRAR OFICINA", bg="#f39c12", fg="white", font=("Arial", 10, "bold"),
                  command=self.controller.guardar_oficina).pack(pady=20)

    def cargar_img(self):
        self.rf = filedialog.askopenfilename()
        if self.rf:
            img = Image.open(self.rf).resize((100, 100))
            self.itk = ImageTk.PhotoImage(img); self.lbl_img.config(image=self.itk, text="")

    def get_datos_oficina(self): return {"ciudad": self.e_of_ciu.get(), "jefe": self.e_of_jefe.get(), "tel": self.e_of_tel.get(), "correo": self.e_of_cor.get()}
    def get_datos_usuario(self): return {"nombre": self.ent_nom.get(), "email": self.ent_em.get(), "fecha": self.cal.get_date().strftime('%d/%m/%Y'), "foto": getattr(self, 'rf', '')}
    def get_datos_propiedad(self): return {"depto": self.p_e["d"].get(), "muni": self.p_e["m"].get(), "ciudad": self.p_e["c"].get(), "precio": self.p_e["p"].get(), "metros": self.p_e["mt"].get()}
    def get_datos_agente(self): return {"nombre": self.e_ag_n.get(), "especialidad": self.cb_es.get()}

    def limpiar_oficina(self):
        for e in [self.e_of_ciu, self.e_of_jefe, self.e_of_tel, self.e_of_cor]: e.delete(0, tk.END)
    def limpiar_usuario(self): 
        self.ent_nom.delete(0, tk.END); self.ent_em.delete(0, tk.END)
        self.lbl_img.config(image="", text="Sin foto")
    def limpiar_propiedad(self): [e.delete(0, tk.END) for e in self.p_e.values()]
    def limpiar_agente(self): self.e_ag_n.delete(0, tk.END); self.cb_es.set("")