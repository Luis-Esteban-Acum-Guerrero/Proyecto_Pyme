import tkinter as tk

ventana = tk.Tk()
ventana.title("Registro de usuario")
ventana.geometry("350x400")

titulo = tk.Label(ventana, text="Registro de usuario", font=("Calibre", 16, "bold"))
titulo.pack(pady=15)

tk.Label(ventana, text="Nombre:").pack()

entrada_nombre = tk.Entry(ventana)
entrada_nombre.pack(pady=5)

tk.Label(ventana, text="Correo:").pack()

entrada_correo = tk.Entry(ventana)
entrada_correo.pack(pady=5)

tk.Label(ventana, text="Numero Telefonico:").pack()

entrada_numero = tk.Entry(ventana)
entrada_numero.pack(pady=5)

tk.Label(ventana, text="ContraseÃ±a:").pack()

entrada_contrasena = tk.Entry(ventana)
entrada_contrasena.pack(pady=5)