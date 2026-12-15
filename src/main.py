
import customtkinter as ctk
from modules.inventario import mostrar_inventario, equipos
# ==========================================
# TECHDESK MANAGER
# Version: 0.2.0
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Colores de la aplicación
FONDO = "#111827"
MENU = "#1E293B"
AZUL = "#2563EB"
TEXTO = "#F8FAFC"
GRIS = "#94A3B8"

# Ventana principal
app = ctk.CTk()
app.title("TechDesk Manager - v0.2.0")
app.geometry("1200x750")
app.minsize(1000, 650)
app.configure(fg_color=FONDO)

# Menú lateral
menu = ctk.CTkFrame(
    app,
    width=230,
    corner_radius=0,
    fg_color=MENU
)

menu.pack(side="left", fill="y")
menu.pack_propagate(False)

# Nombre de la aplicación
ctk.CTkLabel(
    menu,
    text="TECHDESK",
    font=("Segoe UI", 26, "bold"),
    text_color="#60A5FA"
).pack(pady=(35, 0))

ctk.CTkLabel(
    menu,
    text="MANAGER",
    font=("Segoe UI", 14),
    text_color=GRIS
).pack(pady=(0, 35))

# Área principal de contenido
contenido = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

contenido.pack(
    side="right",
    fill="both",
    expand=True,
    padx=30,
    pady=30
)

# Diccionario de botones
botones = {}

# Función para cambiar de pantalla
def mostrar_pantalla(nombre):

    # Eliminar el contenido anterior
    for elemento in contenido.winfo_children():
        elemento.destroy()

    # Resaltar el botón seleccionado
    for opcion, boton in botones.items():
        if opcion == nombre:
            boton.configure(fg_color=AZUL)
        else:
            boton.configure(fg_color="transparent")

    # Título de la pantalla
    ctk.CTkLabel(
        contenido,
        text=nombre,
        font=("Segoe UI", 30, "bold"),
        text_color=TEXTO
    ).pack(anchor="w", pady=(0, 10))

    # Mostrar el panel principal
    if nombre == "Panel principal":
        mostrar_dashboard()
    elif nombre == "Inventario":
        mostrar_inventario(contenido)
    else:
        ctk.CTkLabel(
            contenido,
            text="Módulo en desarrollo",
            font=("Segoe UI", 18),
            text_color=GRIS
        ).pack(pady=50)


# Función del panel principal
def mostrar_dashboard():

    ctk.CTkLabel(
        contenido,
        text="Bienvenido a TechDesk Manager",
        font=("Segoe UI", 15),
        text_color=GRIS
    ).pack(anchor="w", pady=(0, 25))

    tarjetas = ctk.CTkFrame(
        contenido,
        fg_color="transparent"
    )

    tarjetas.pack(fill="x")

    # Datos iniciales
    estadisticas = [
        ("Equipos", str(len(equipos)), "#60A5FA"),
        ("Usuarios", "0", "#34D399"),
        ("Incidencias", "0", "#FBBF24"),
        ("Mantenimientos", "0", "#A78BFA")
    ]

    # Crear tarjetas
    for nombre, cantidad, color in estadisticas:

        tarjeta = ctk.CTkFrame(
            tarjetas,
            fg_color=MENU,
            corner_radius=12
        )

        tarjeta.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        ctk.CTkLabel(
            tarjeta,
            text=nombre,
            font=("Segoe UI", 13),
            text_color=GRIS
        ).pack(pady=(20, 5), padx=8)

        ctk.CTkLabel(
            tarjeta,
            text=cantidad,
            font=("Segoe UI", 32, "bold"),
            text_color=color
        ).pack(pady=(0, 20))

    # Actividad reciente
    actividad = ctk.CTkFrame(
        contenido,
        fg_color=MENU,
        corner_radius=12
    )

    actividad.pack(fill="x", pady=30)

    ctk.CTkLabel(
        actividad,
        text="Actividad reciente",
        font=("Segoe UI", 20, "bold")
    ).pack(anchor="w", padx=20, pady=20)

    ctk.CTkLabel(
        actividad,
        text="No hay actividad registrada",
        text_color=GRIS
    ).pack(pady=(20, 50))


# Opciones del menú lateral
opciones = [
    "Panel principal",
    "Inventario",
    "Usuarios",
    "Incidencias",
    "Mantenimiento",
    "Informes",
    "Configuración"
]

# Crear los botones del menú
for opcion in opciones:

    boton = ctk.CTkButton(
        menu,
        text=opcion,
        height=45,
        corner_radius=8,
        font=("Segoe UI", 14),
        fg_color="transparent",
        hover_color="#334155",
        anchor="w",
        command=lambda nombre=opcion: mostrar_pantalla(nombre)
    )

    boton.pack(fill="x", padx=15, pady=4)

    botones[opcion] = boton


# Versión de la aplicación
ctk.CTkLabel(
    menu,
    text="Versión 0.2.0",
    text_color=GRIS
).pack(side="bottom", pady=20)

# Mostrar pantalla inicial
mostrar_pantalla("Panel principal")

# Ejecutar aplicación
app.mainloop()
