import sqlite3

class Database:
    def __init__(self, db_name="database/sistema.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.crear_tablas()

    def crear_tablas(self):
        # Tablas anteriores
        self.cursor.execute("CREATE TABLE IF NOT EXISTS usuarios (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, email TEXT, fecha TEXT, foto_ruta TEXT)")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS propiedades (id INTEGER PRIMARY KEY AUTOINCREMENT, departamento TEXT, municipio TEXT, ciudad TEXT, precio REAL, metros REAL)")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS agentes (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre_completo TEXT, especialidad TEXT)")
        
        # NUEVA TABLA: Oficinas
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS oficinas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ciudad TEXT,
                    nombre_jefe TEXT,
                    telefono_jefe TEXT,
                    correo_jefe TEXT)""")
        self.conn.commit()

    def insertar_usuario(self, n, e, f, ft):
        self.cursor.execute("INSERT INTO usuarios (nombre, email, fecha, foto_ruta) VALUES (?,?,?,?)", (n,e,f,ft)); self.conn.commit(); return True

    def insertar_propiedad(self, d, m, c, p, mt):
        self.cursor.execute("INSERT INTO propiedades (departamento, municipio, ciudad, precio, metros) VALUES (?,?,?,?,?)", (d,m,c,p,mt)); self.conn.commit(); return True

    def insertar_agente(self, n, es):
        self.cursor.execute("INSERT INTO agentes (nombre_completo, especialidad) VALUES (?,?)", (n,es)); self.conn.commit(); return True

    def insertar_oficina(self, ciudad, jefe, tel, correo):
        self.cursor.execute("INSERT INTO oficinas (ciudad, nombre_jefe, telefono_jefe, correo_jefe) VALUES (?,?,?,?)", (ciudad, jefe, tel, correo))
        self.conn.commit(); return True

    def obtener_todo(self, tabla):
        self.cursor.execute(f"SELECT * FROM {tabla}")
        return self.cursor.fetchall()