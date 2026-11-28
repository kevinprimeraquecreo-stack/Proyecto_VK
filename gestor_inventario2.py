import tkinter as tk
from tkinter import ttk, messagebox

#Proyecto VK
stock = {}

#Funciones de inventario
def agregar_producto():
    nombre = entrada_nombre.get().strip().lower()

    if nombre == "":
        messagebox.showwarning("Aviso", "Ingrese un nombre valido.")
        return

    try:
        precio = float(entrada_precio.get())
        cantidad = int(entrada_cantidad.get())
    except ValueError:
        messagebox.showerror(
            "Error", "Ingrese un precio y cantidad válidos."
        )
        return

    if precio < 0 or cantidad < 0:
        messagebox.showwarning(
            "Aviso", "Los valores no pueden ser negativos."
        )
        return

    if nombre in stock:
        stock [nombre] = {
            "Precio": precio,
            "Cantidad": cantidad
        }
        mensaje = f"Producto {nombre} registrado correctamente."

    actualizar_tabla()
    limpiar_campos
    messagebox.showinfo("Inventario VK", mensaje)


def actualizar_producto():
    nombre = entrada_nombre.get().strip