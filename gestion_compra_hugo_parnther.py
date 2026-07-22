"""
Script para la gestion de una compra de cliente.

Pone en practica el uso de *args y **kwargs, ademas de operaciones sobre
una coleccion de productos: filtrar por precio, ordenar, y calcular el
producto mas caro, el mas barato y el promedio de precios.
"""

PRECIO_MINIMO_DESTACADO = 1000


def registrar_cliente(**kwargs):
    """Registra la informacion del cliente usando argumentos con nombre.

    Args:
        **kwargs: Datos del cliente (por ejemplo nombre, ciudad,
            metodo_pago).

    Returns:
        dict: Diccionario con la informacion del cliente registrada.
    """
    return kwargs


def calcular_total(*precios):
    """Calcula el total de una compra a partir de precios sueltos.

    Args:
        *precios (float): Cantidad variable de precios de productos.

    Returns:
        float: Suma total de los precios recibidos.
    """
    return sum(precios)


def calcular_promedio(*precios):
    """Calcula el promedio de una serie de precios.

    Args:
        *precios (float): Cantidad variable de precios de productos.

    Returns:
        float: Promedio de los precios. Retorna 0 si no hay precios.
    """
    if not precios:
        return 0
    return sum(precios) / len(precios)


def filtrar_por_precio(productos, precio_minimo=PRECIO_MINIMO_DESTACADO):
    """Filtra los productos cuyo precio supera un valor minimo.

    Args:
        productos (dict): Diccionario {nombre: precio}.
        precio_minimo (float): Precio minimo (exclusivo) para incluir.

    Returns:
        list[str]: Nombres de los productos con precio mayor al minimo.
    """
    return [nombre for nombre, precio in productos.items() if precio > precio_minimo]


def ordenar_por_precio(productos):
    """Ordena los productos de menor a mayor precio.

    Args:
        productos (dict): Diccionario {nombre: precio}.

    Returns:
        list[tuple]: Lista de tuplas (nombre, precio) ordenadas por precio.
    """
    return sorted(productos.items(), key=lambda item: item[1])


def producto_mas_caro(productos):
    """Determina el producto con el precio mas alto.

    Args:
        productos (dict): Diccionario {nombre: precio}.

    Returns:
        str: Nombre del producto mas caro.
    """
    return max(productos, key=productos.get)


def producto_mas_barato(productos):
    """Determina el producto con el precio mas bajo.

    Args:
        productos (dict): Diccionario {nombre: precio}.

    Returns:
        str: Nombre del producto mas barato.
    """
    return min(productos, key=productos.get)


def generar_resumen(cliente, productos):
    """Genera el resumen completo de la compra en formato de texto.

    Args:
        cliente (dict): Informacion del cliente.
        productos (dict): Diccionario {nombre: precio}.

    Returns:
        str: Texto formateado con el resumen de la compra.
    """
    total = calcular_total(*productos.values())
    promedio = calcular_promedio(*productos.values())
    mayores = filtrar_por_precio(productos)
    ordenados = ordenar_por_precio(productos)

    lineas = []
    lineas.append("==============================")
    lineas.append("        RESUMEN DE COMPRA")
    lineas.append("==============================")

    lineas.append("Cliente:")
    lineas.append(f"Nombre : {cliente.get('nombre', '')}")
    lineas.append(f"Ciudad : {cliente.get('ciudad', '')}")
    lineas.append(f"Metodo de pago : {cliente.get('metodo_pago', '')}")

    lineas.append("Productos adquiridos:")
    for nombre, precio in productos.items():
        lineas.append(f"{nombre:<18} Bs {precio}")

    lineas.append(f"Total: Bs {total}")
    lineas.append(f"Promedio: Bs {promedio:.2f}")

    lineas.append("Producto mas caro:")
    lineas.append(producto_mas_caro(productos))

    lineas.append("Producto mas barato:")
    lineas.append(producto_mas_barato(productos))

    lineas.append(f"Productos mayores a Bs{PRECIO_MINIMO_DESTACADO}")
    lineas.append("--------------------------")
    for nombre in mayores:
        lineas.append(nombre)

    lineas.append("Productos ordenados")
    lineas.append("-------------------")
    for nombre, _ in ordenados:
        lineas.append(nombre)

    return "\n".join(lineas)


def ejecutar_programa():
    """Registra una compra de ejemplo y muestra el resumen por pantalla.

    Returns:
        None
    """
    cliente = registrar_cliente(
        nombre="Juan Perez",
        ciudad="La Paz",
        metodo_pago="Tarjeta",
    )

    productos = {
        "Laptop Lenovo": 5200,
        "Mouse Logitech": 120,
        "Monitor Samsung": 1800,
    }

    print(generar_resumen(cliente, productos))


if __name__ == "__main__":
    ejecutar_programa()
