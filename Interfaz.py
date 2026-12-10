import tkinter as tk
from tkinter import ttk, messagebox

import inventario

#Botones

def agregar_producto():
    try:
        mensaje = inventario.agregar(
            entrada_nombre.get(),
            entrada_precio.get(),
            entrada_cantidad.get()
        )
    except ValueError as error:
        #Avisa que esta mal algo
        messagebox.showerror("Error", str(error))
        return

    actualizar_tabla()
    limpiar_campos()
    messagebox.showinfo("Inventario VK", mensaje)


def actualizar_productos():
    try:
        mensaje = inventario.actualizar(
            entrada_nombre.get(),
            entrada_precio.get(),
            entrada_cantidad.get(),
        )
    except ValueError as error:
        messagebox.showerror("Error", str(error))
        return

    actualizar_tabla()
    limpiar_campos()
    messagebox.showinfo("Inventario VK", mensaje)


def eliminar_producto():
    seleccionado = tabla.selection()

    if not seleccionado:
        messagebox.showwarning("Aviso", "Seleccione un producto de la tabla.")
        return

    confirmar = messagebox.askyesno(
        "Confirmar eliminación",
        "¿Estás seguro de eliminar este producto?"
    )

    if not confirmar:
        return

    # str(...) porque la tabla convierte nombres como "123" en números
    nombre = str(tabla.item(seleccionado[0])["values"][0])

    try:
        inventario.eliminar(nombre)
    except ValueError as error:
        messagebox.showerror("Error", str(error))
        return

    actualizar_tabla()
    limpiar_campos()
    messagebox.showinfo("Inventario VK", "Producto eliminado correctamente.")


def buscar_producto():
    texto = entrada_busqueda.get()

    if texto.strip() == "":
        actualizar_tabla()
        return

    resultado = inventario.buscar(texto)

    tabla.delete(*tabla.get_children())

    if resultado is None:
        messagebox.showinfo("Busqueda", "Producto no encontrado.")
    else:
        insertar_fila(*resultado)


#funciones auxiliares de la interfaz

def insertar_fila(nombre, precio, cantidad):
    tabla.insert("", "end", values=(nombre, f"{precio:.2f}", cantidad))


def actualizar_tabla():
    tabla.delete(*tabla.get_children())

    for nombre, precio, cantidad in inventario.listar():
        insertar_fila(nombre, precio, cantidad)


def limpiar_campos():
    entrada_nombre.delete(0, tk.END)
    entrada_precio.delete(0, tk.END)
    entrada_cantidad.delete(0, tk.END)


def seleccionar_producto(event):
    seleccionado = tabla.selection()

    if seleccionado:
        datos = tabla.item(seleccionado[0])["values"]

        limpiar_campos()

        entrada_nombre.insert(0, datos[0])
        entrada_precio.insert(0, datos[1])
        entrada_cantidad.insert(0, datos[2])


def iniciar():
    """Pone la ventana a funcionar. La llama main.py."""
    ventana.mainloop()


# CONSTRUCCIÓN DE LA VENTANA

ventana = tk.Tk()

ventana.title("Proyecto VK - Gestor de Inventario")
ventana.geometry("850x600")
ventana.configure(bg="#20232A")
ventana.minsize(700, 500)


#Titulo principal

titulo = tk.Label(
    ventana,
    text="Proyecto VK",
    font=("Arial", 24, "bold"),
    bg="#20232A",
    fg="white"
)
titulo.pack(pady=(20, 5))

subtitulo = tk.Label(
    ventana,
    text="Sistema de gestión de inventario",
    font=("Arial", 11),
    bg="#20232A",
    fg="#AAB2BF"
)
subtitulo.pack(pady=(0, 20))


#Formulario de productos

marco_formulario = tk.LabelFrame(
    ventana,
    text="Datos del producto",
    font=("Arial", 11, "bold"),
    bg="#20232A",
    fg="White",
    padx=15,
    pady=15
)
marco_formulario.pack(fill="x", padx=25, pady=5)

tk.Label(marco_formulario, text="Nombre:", bg="#20232A", fg="White").grid(
    row=0, column=0, padx=5, pady=5
)
entrada_nombre = tk.Entry(marco_formulario, width=22)
entrada_nombre.grid(row=0, column=1, padx=5)

tk.Label(marco_formulario, text="Precio:", bg="#20232A", fg="White").grid(
    row=0, column=2, padx=5
)
entrada_precio = tk.Entry(marco_formulario, width=15)
entrada_precio.grid(row=0, column=3, padx=5)

tk.Label(marco_formulario, text="Cantidad:", bg="#20232A", fg="White").grid(
    row=0, column=4, padx=5
)
entrada_cantidad = tk.Entry(marco_formulario, width=12)
entrada_cantidad.grid(row=0, column=5, padx=5)


#Botones de operaciones

marco_botones = tk.Frame(ventana, bg="#20232A")
marco_botones.pack(pady=15)

boton_agregar = tk.Button(
    marco_botones, text="Agregar productos", command=agregar_producto,
    bg="#198754", fg="White", width=17, pady=8
)
boton_agregar.grid(row=0, column=0, padx=5)

boton_actualizar = tk.Button(
    marco_botones, text="Actualizar producto", command=actualizar_productos,
    bg="#0D6EFD", fg="White", width=17, pady=8
)
boton_actualizar.grid(row=0, column=1, padx=5)

boton_eliminar = tk.Button(
    marco_botones, text="Eliminar producto", command=eliminar_producto,
    bg="#DC3545", fg="White", width=17, pady=8
)
boton_eliminar.grid(row=0, column=2, padx=5)


#Buscar productos

marco_busqueda = tk.LabelFrame(ventana, bg="#20232A")
marco_busqueda.pack(fill="x", padx=30, pady=10)

tk.Label(marco_busqueda, text="Buscar productos:", bg="#20232A", fg="White").pack(
    side="left", padx=5, pady=5
)

entrada_busqueda = tk.Entry(marco_busqueda, width=30)
entrada_busqueda.pack(side="left", padx=5)

tk.Button(
    marco_busqueda, text="Buscar", command=buscar_producto,
    bg="#0D6EFD", fg="White"
).pack(side="left", padx=5)


#Tabla de inventario

marco_tabla = tk.Frame(ventana)
marco_tabla.pack(fill="both", expand=True, padx=25, pady=15)

tabla = ttk.Treeview(
    marco_tabla,
    columns=("Nombre", "Precio", "Cantidad"),
    show="headings"
)

tabla.heading("Nombre", text="Nombre")
tabla.heading("Precio", text="Precio")
tabla.heading("Cantidad", text="Cantidad")

tabla.column("Nombre", width=300)
tabla.column("Precio", width=150, anchor="center")
tabla.column("Cantidad", width=150, anchor="center")

tabla.pack(fill="both", expand=True)

tabla.bind("<<TreeviewSelect>>", seleccionar_producto)