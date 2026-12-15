
import customtkinter as ctk
from tkinter import messagebox

# Colores del módulo
MENU = "#1E293B"
AZUL = "#2563EB"
GRIS = "#94A3B8"

# Lista de equipos registrados
equipos = []


def mostrar_inventario(contenido):

    ctk.CTkLabel(
        contenido,
        text="Gestión de equipos informáticos",
        font=("Segoe UI", 16),
        text_color=GRIS
    ).pack(anchor="w", pady=(0, 15))

    # Formulario de registro
    formulario = ctk.CTkFrame(
        contenido,
        fg_color=MENU,
        corner_radius=12
    )
    formulario.pack(fill="x")

    formulario.grid_columnconfigure(0, weight=1)
    formulario.grid_columnconfigure(1, weight=1)

    ctk.CTkLabel(
        formulario,
        text="Registrar nuevo equipo",
        font=("Segoe UI", 20, "bold")
    ).grid(
        row=0, column=0, columnspan=2,
        sticky="w", padx=20, pady=15
    )

    # Función para crear campos de texto
    def crear_campo(texto, ejemplo, fila, columna):

        ctk.CTkLabel(
            formulario,
            text=texto
        ).grid(
            row=fila, column=columna,
            sticky="w", padx=20
        )

        entrada = ctk.CTkEntry(
            formulario,
            placeholder_text=ejemplo,
            height=35
        )

        entrada.grid(
            row=fila + 1, column=columna,
            sticky="ew", padx=20, pady=(0, 10)
        )

        return entrada

    # Campos del formulario
    nombre = crear_campo(
        "Nombre del equipo", "PC-001", 1, 0
    )

    marca = crear_campo(
        "Marca", "HP", 3, 0
    )

    modelo = crear_campo(
        "Modelo", "ProDesk 600", 3, 1
    )

    serie = crear_campo(
        "Número de serie", "SN-001", 5, 0
    )

    # Selector de dispositivo
    ctk.CTkLabel(
        formulario,
        text="Tipo de dispositivo"
    ).grid(row=1, column=1, sticky="w", padx=20)

    tipo = ctk.CTkOptionMenu(
        formulario,
        values=[
            "Sobremesa",
            "Portátil",
            "Servidor",
            "Impresora",
            "Monitor",
            "Router",
            "Switch",
            "Otro"
        ],
        height=35
    )

    tipo.grid(
        row=2, column=1,
        sticky="ew", padx=20, pady=(0, 10)
    )

    # Selector de estado
    ctk.CTkLabel(
        formulario,
        text="Estado"
    ).grid(row=5, column=1, sticky="w", padx=20)

    estado = ctk.CTkOptionMenu(
        formulario,
        values=[
            "Operativo",
            "En reparación",
            "Fuera de servicio"
        ],
        height=35
    )

    estado.grid(
        row=6, column=1,
        sticky="ew", padx=20, pady=(0, 10)
    )

    # Área del listado de equipos
    listado = ctk.CTkScrollableFrame(
        contenido,
        label_text="Equipos registrados",
        fg_color=MENU,
        corner_radius=12
    )

    # Actualizar el listado
    def actualizar_listado():

        for elemento in listado.winfo_children():
            elemento.destroy()

        if not equipos:
            ctk.CTkLabel(
                listado,
                text="No hay equipos registrados",
                text_color=GRIS
            ).pack(pady=20)

        for equipo in equipos:

            fila = ctk.CTkFrame(
                listado,
                fg_color="#334155"
            )
            fila.pack(fill="x", pady=5, padx=5)

            texto = (
                f"{equipo['nombre']} | "
                f"{equipo['tipo']} | "
                f"{equipo['marca']} "
                f"{equipo['modelo']}\n"
                f"Serie: {equipo['serie']} | "
                f"Estado: {equipo['estado']}"
            )

            ctk.CTkLabel(
                fila,
                text=texto,
                justify="left"
            ).pack(side="left", padx=10, pady=10)

            ctk.CTkButton(
                fila,
                text="Eliminar",
                width=80,
                fg_color="#DC2626",
                hover_color="#B91C1C",
                command=lambda e=equipo: eliminar_equipo(e)
            ).pack(side="right", padx=10)

    # Eliminar un equipo
    def eliminar_equipo(equipo):

        confirmar = messagebox.askyesno(
            "Eliminar equipo",
            f"¿Eliminar {equipo['nombre']}?"
        )

        if confirmar:
            equipos.remove(equipo)
            actualizar_listado()

    # Registrar un equipo
    def registrar_equipo():

        if not nombre.get().strip() or \
           not marca.get().strip() or \
           not serie.get().strip():

            messagebox.showwarning(
                "Campos obligatorios",
                "Completa el nombre, la marca "
                "y el número de serie."
            )
            return

        for equipo in equipos:
            if equipo["serie"].lower() == serie.get().strip().lower():
                messagebox.showwarning(
                    "Equipo duplicado",
                    "El número de serie ya existe."
                )
                return

        nuevo_equipo = {
            "nombre": nombre.get().strip(),
            "tipo": tipo.get(),
            "marca": marca.get().strip(),
            "modelo": modelo.get().strip(),
            "serie": serie.get().strip(),
            "estado": estado.get()
        }

        equipos.append(nuevo_equipo)

        # Limpiar los campos
        nombre.delete(0, "end")
        marca.delete(0, "end")
        modelo.delete(0, "end")
        serie.delete(0, "end")

        tipo.set("Sobremesa")
        estado.set("Operativo")

        actualizar_listado()

    # Botón de registro
    ctk.CTkButton(
        formulario,
        text="+ Registrar equipo",
        height=40,
        fg_color=AZUL,
        command=registrar_equipo
    ).grid(
        row=7, column=0, columnspan=2,
        sticky="ew", padx=20, pady=15
    )

    listado.pack(
        fill="both",
        expand=True,
        pady=(15, 0)
    )

    actualizar_listado()
