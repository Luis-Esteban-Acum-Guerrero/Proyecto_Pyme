import tkinter as tk 
from tkinter import messagebox
import datetime

from clases.usuario import Usuario

class Aplicacion:
    # Mantiene los usuarios registrados mientras la aplicación está abierta.
    def __init__(self):
        self.usuarios = []
        self.entrada_nombre = None
        self.ventana = tk.Tk()
        self.ventana.title("Registro de usuario")
        self.ventana.geometry("350x400")

        # La ventana se construye al iniciar la aplicación.
        self.ventana_registro()
    
    # Crea y guarda las entradas para poder leerlas al pulsar Registrar.
    def ventana_registro(self):
        tk.Label(self.ventana, text="Nombre:").pack()

        self.entrada_nombre = tk.Entry(self.ventana)
        self.entrada_nombre.pack(pady=5)

        tk.Label(self.ventana, text="Correo:").pack()

        self.entrada_correo = tk.Entry(self.ventana)
        self.entrada_correo.pack(pady=5)

        tk.Label(self.ventana, text="Número telefónico:").pack()

        self.entrada_numero = tk.Entry(self.ventana)
        self.entrada_numero.pack(pady=5)

        tk.Label(self.ventana, text="Contraseña:").pack()

        self.entrada_contrasena = tk.Entry(self.ventana, show="😊")
        self.entrada_contrasena.pack(pady=5)

        boton_registrar = tk.Button(
            self.ventana,
            text="Registrar",
            command=self.registrar_usuario,
        )
        boton_registrar.pack(pady=5)

    # Valida el formulario, crea el Usuario y lo conserva en memoria.
    def registrar_usuario(self):
        nombre = self.entrada_nombre.get().strip()
        correo = self.entrada_correo.get().strip().casefold()
        contrasena = self.entrada_contrasena.get()
        numero = self.entrada_numero.get().strip()

        if not nombre or not correo or not numero or not contrasena:
            messagebox.showwarning(
                "Datos incompletos",
                "Debes completar todos los campos.",
            )
            return None

        # Acepta una dirección con usuario y dominio, por ejemplo nombre@dominio.com.
        partes_correo = correo.split("@")
        if len(partes_correo) != 2 or not partes_correo[0] or "." not in partes_correo[1]:
            messagebox.showwarning("Correo inválido", "Ingresa un correo válido.")
            return None

        if any(usuario.correo.casefold() == correo for usuario in self.usuarios):
            messagebox.showwarning(
                "Correo registrado",
                "Ya existe una cuenta con ese correo.",
            )
            return None

        # Los datos quedan disponibles durante esta ejecución; aún no se guardan en disco.
        usuario = Usuario(
            id=len(self.usuarios) + 1,
            nombre=nombre,
            contrasena=contrasena,
            contacto=numero,
            fecha_creacion=datetime.datetime.now().isoformat(timespec="seconds"),
            n_consultas=0,
            n_resenas=0,
            cuenta_verificada=False,
            correo=correo,
            estado_activo=True,
        )
        self.usuarios.append(usuario)

        for entrada in (
            self.entrada_nombre,
            self.entrada_correo,
            self.entrada_numero,
            self.entrada_contrasena,
        ):
            entrada.delete(0, tk.END)

        messagebox.showinfo("Registro exitoso", f"Bienvenido, {usuario.nombre}.")
        return usuario

    def acciones(self):
        # Agrupa las acciones relacionadas en la parte inferior de la ventana.
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(pady=20)

        realizar_consulta = tk.Button(contenedor, text="Realizar consulta")
        realizar_consulta.pack(side="left", padx=10)

        realizar_resena = tk.Button(contenedor, text="Realizar reseÃ±a")
        realizar_resena.pack(side="left", padx=10)
    
    def ejecutar(self):
        # Tkinter procesa aquí los clics y mantiene abierta la ventana.
        self.ventana.mainloop()
