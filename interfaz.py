import tkinter as tk 
from tkinter import messagebox
import datetime

from clases.administrador import Administrador, Usuario
from clases.empresa import Empresa



class Aplicacion:
    #Constructor Clase Aplicacion
    def __init__(self):

        self.ventana = tk.Tk()
        self.ventana.title("Registro de usuario")
        self.ventana.geometry("350x400")

        self.ventana_registro()
    
    #Función para crear y definir interfaz con componentes de tkinter
    def ventana_registro(self):
        tk.Label(self.ventana, text="Nombre:").pack()

        self.entrada_nombre = tk.Entry(self.ventana)
        self.entrada_nombre.pack(pady=5)

        tk.Label(self.ventana, text="Correo:").pack()

        self.entrada_correo = tk.Entry(self.ventana)
        self.entrada_correo.pack(pady=5)

        tk.Label(self.ventana, text="Numero Telefonico:").pack()

        self.entrada_numero = tk.Entry(self.ventana)
        self.entrada_numero.pack(pady=5)

        tk.Label(self.ventana, text="Contrasena:").pack()

        self.entrada_contrasena = tk.Entry(self.ventana)
        self.entrada_contrasena.pack(pady=5)

        btn= tk.Button(self.ventana, text="Registrar", command=self.registrar).pack(pady=5)

    #Comentario 3
    def registrar(self):
            nombre = self.entrada_nombre.get().strip()
            correo = self.entrada_correo.get().strip()
            contrasena = self.entrada_contrasena.get().strip()
            numero = self.entrada_numero.get().strip()
            

            if not nombre or not correo or not numero or not contrasena:
                messagebox.showwarning(
                "Datos incompletos",
                "Debes ingresar todos los parametros."
            )
            fecha_creacion = datetime.datetime.now()
            usuario=Usuario(nombre,correo,contrasena,numero, fecha_creacion)
            return

    def acciones(self):
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(pady=20)

        realizar_consulta = tk.Button(contenedor, text="Realizar consulta")
        realizar_consulta.pack(side="left", padx=10)

        realizar_resena = tk.Button(contenedor, text="Realizar reseÃ±a")
        realizar_resena.pack(side="left", padx=10)
    
    def ejecutar(self):
        self.ventana.mainloop()
