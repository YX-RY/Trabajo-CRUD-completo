import tkinter as tk
import os
from models.database import Database
from views.formulario_view import FormularioView
from controllers.usuario_controller import UsuarioController

if __name__ == "__main__":
    
    if not os.path.exists('database'): os.makedirs('database')
    if not os.path.exists('assets'): os.makedirs('assets')
    
    root = tk.Tk()
    root.title("SISTEMA INMOBILIARIO INTEGRAL MVC")
    root.geometry("600x800")

    try:
       
        root.iconbitmap("assets/favicon.ico")
    except:
        
        try:
            img_icon = tk.PhotoImage(file="assets/favicon.png")
            root.iconphoto(False, img_icon)
        except:
            print("No se encontró el archivo de icono, se usará el de defecto.")

    m = Database()
    c = UsuarioController(m)
    v = FormularioView(root, c)
    c.view = v
    
    root.mainloop()