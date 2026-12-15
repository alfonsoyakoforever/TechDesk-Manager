
import customtkinter as ctk

# Configuración de la apariencia
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Crear la ventana principal
app = ctk.CTk()

# Configurar la ventana
app.title("TechDesk Manager")
app.geometry("1000x650")
app.minsize(800, 500)

# Crear el título
titulo = ctk.CTkLabel(
    app,
    text="TechDesk Manager",
    font=("Segoe UI", 32, "bold")
)

titulo.pack(pady=40)

# Crear el subtítulo
subtitulo = ctk.CTkLabel(
    app,
    text="Sistema de gestión informática",
    font=("Segoe UI", 16)
)

subtitulo.pack(pady=10)

# Mantener abierta la ventana
app.mainloop()
