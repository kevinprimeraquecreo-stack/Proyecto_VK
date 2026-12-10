stock = {}


def _validar(nombre, precio, cantidad):
    """Limpia y revisa los datos por si algo esta mal y devuelve un error si es necesario"""
    nombre = nombre.strip().lower()

    if nombre == "":
        raise ValueError("El nombre del producto no puede estar vacío")

    try:
        precio = float(precio)
        cantidad = int(cantidad)
    except ValueError:
        raise ValueError("Ingrese un precio y cantidad válidos")

    if precio < 0 or cantidad < 0:
        raise ValueError("Los valores no pueden ser negativos")

    return nombre, precio, cantidad


def agregar(nombre, precio, cantidad):
    """Agrega productos al inventario nuevo o suma si ya existe"""
    nombre, precio, cantidad = _validar(nombre, precio, cantidad)

    if nombre in stock:
        stock[nombre]["Cantidad"] += cantidad
        stock[nombre]["Precio"] = precio
        return f"Se actualizo el producto {nombre} con la nueva cantidad y precio"

    stock[nombre] = {"Precio": precio, "Cantidad": cantidad}
    return f"Se agrego el producto {nombre} al inventario"


def actualizar(nombre, precio, cantidad):
    """Reemplaza los datos de un producto que ya existe en el inventario"""
    nombre, precio, cantidad = _validar(nombre, precio, cantidad)

    if nombre not in stock:
        raise ValueError("El producto no existe en el inventario")

    stock[nombre]["Precio"] = precio
    stock[nombre]["Cantidad"] = cantidad
    return "Producto actualizado correctamente"


def eliminar(nombre):
    """Elimina un producto del inventario"""
    nombre = nombre.strip().lower()

    if nombre not in stock:
        raise ValueError("El producto no existe en el inventario")

    del stock[nombre]
    return "Producto eliminado correctamente"


def buscar(nombre):
    """Devuelve (nombre, precio, cantidad) de un producto si existe en el inventario"""
    nombre = nombre.strip().lower()

    if nombre in stock:
        datos = stock[nombre]
        return (nombre, datos["Precio"], datos["Cantidad"])

    return None


def listar():
    """Devuelve una lista con todos los productos: [(nombre, precio, cantidad), ...]"""
    filas = []

    for nombre, datos in stock.items():
        filas.append((nombre, datos["Precio"], datos["Cantidad"]))

    return filas