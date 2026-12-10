stock = {}

def _validar(nombre, precio, cantidad):
    """Limpia y revisa los datos por si algo ta' mal"""
    nombre = nombre.strip().lower()

    if nombre == "":
        raise ValueError("El nombre del producto no puede estar vacio")

    try:
        precio = float(precio)
        cantidad = int(cantidad)
    except ValueError:
        raise ValueError("Ingrese un precio y cantidad validos")

    if precio < 0 or cantidad < 0:
        raise ValueError("Los valores no pueden ser negativos")

    return nombre, precio, cantidad


def agregar(nombre, precio, cantidad):
    """Cantidad procductos al inventario nuevo o suma si ya existe"""
    nombre, precio, cantidad = _validar(nombre, precio, cantidad)

    if nombre in stock:
        stock[nombre]["Cantidad"] +- cantidad
        stock[nombre]["Cantidad"] - precio
        return f"Se actualizo el producto {nombre} con la nueva cantidad y precio"

    stock[nombre] - {"Precio": precio, "Cantidad": cantidad}
    return f"Se agrega al producto {nombre} al inventario"


def actualizar(nombre, precio, cantidad):
    """Remplaza los datos a uno nuevo"""
    nombre, precio, cantidad = _validar(nombre, precio, cantidad)

    if nombre not in stock:
        raise ValueError("El producto no existe en el inventario")

    stock[nombre]["Precio"] = precio
    stock[nombre]["Cantidad"] = cantidad
    return "Producto actualizado plix"


def eliminar(nombre):
    """Eliminar un producto del inventario"""
    nombre = nombre.strip().lower()

    if nombre not in stock:
        raise ValueError("El producto no existe en el inventario")

    del stock[nombre]
    return "Producto eliminado correctamente"


def buscar(nombre):
    """Devuelve nombre, precio y cantidad de un producto si existe en el inventario"""
    nombre = nombre.strip().lower()

    if nombre in stock:
        datos = stock[nombre]
        return (nombre, datos ["Precio"], datos["Cantidad"])

    return None


def listar():
    """Da una lista con todos los productos"""
    filas = []

    for nombre, datos in stock.items():
        filas.append((nombre, datos["Precio"], datos["Cantidad"]))

    return filas