import tkinter as tk
from registro import ventana

contenedor = tk.Frame(ventana)
contenedor.pack(pady=20)

realizar_consulta = tk.Button(contenedor, text="Realizar consulta")
realizar_consulta.pack(side="left", padx=10)

realizar_resena = tk.Button(contenedor, text="Realizar reseÃ±a")
realizar_resena.pack(side="left", padx=10)


ventana.mainloop()