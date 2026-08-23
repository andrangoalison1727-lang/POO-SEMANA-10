from pathlib import Path

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante


opciones_menu = (
    ("1", "Registrar producto"),
    ("2", "Buscar producto"),
    ("3", "Actualizar producto"),
    ("4", "Eliminar producto"),
    ("5", "Listar productos"),
    ("6", "Registrar usuario"),
    ("7", "Listar usuarios"),
    ("8", "Mostrar categorias"),
    ("0", "Salir"),
)


def mostrar_menu() -> None:
    print("\n==== MENU DEL RESTAURANTE ====")
    for numero, descripcion in opciones_menu:
        print(f"{numero}. {descripcion}")


def pedir_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def registrar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    print("\n--- Registrar Producto ---")

    nombre = input("Nombre del producto: ").strip()
    codigo = input("Código del producto: ").strip()
    categoria = input("Categoría del producto: ").strip()

    try:
        precio = float(input("Precio del producto: "))
    except ValueError:
        print("Error: El precio debe ser un número válido.")
        return

    producto = Producto(nombre, codigo, precio, categoria)
    registrado = restaurante.registrar_producto(producto)

    if registrado:
        archivo_servicio.guardar_productos(restaurante.listar_productos())
        print("Producto registrado correctamente.")
    else:
        print("Ya existe un producto con ese código.")


def buscar_producto(restaurante: Restaurante) -> None:
    print("\n--- Buscar Producto ---")

    codigo = input("Código del producto: ").strip()
    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
    else:
        print(producto)


def actualizar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    print("\n--- Actualizar Producto ---")

    codigo = pedir_texto("Codigo del producto: ")

    if restaurante.buscar_producto(codigo) is None:
        print("Producto no encontrado.")
        return

    nuevo_nombre = pedir_texto("Nuevo nombre: ")
    nueva_categoria = pedir_texto("Nueva categoría: ")

    try:
        nuevo_precio = float(pedir_texto("Nuevo precio: "))

        nuevo_producto = Producto(
            nuevo_nombre,
            codigo,
            nuevo_precio,
            nueva_categoria,
        )

        actualizado = restaurante.actualizar_producto(
            codigo,
            nuevo_producto,
        )

        if actualizado:
            archivo_servicio.guardar_productos(
                restaurante.listar_productos()
            )
            print("Producto actualizado correctamente.")
        else:
            print("Producto no encontrado.")

    except ValueError as error:
        print(error)


def eliminar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    print("\n--- Eliminar Producto ---")

    codigo = pedir_texto("Código del producto: ")
    eliminado = restaurante.eliminar_producto(codigo)

    if eliminado:
        archivo_servicio.guardar_productos(
            restaurante.listar_productos()
        )
        print("Producto eliminado.")
    else:
        print("Producto no encontrado.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- Listar Productos ---")

    productos = restaurante.listar_productos()

    if len(productos) == 0:
        print("No existen productos registrados.")
        return

    for indice, producto in enumerate(productos, start=1):
        print(f"{indice}. {producto}")


def registrar_usuario(restaurante: Restaurante) -> None:
    print("\n--- Registrar usuario ---")

    identificacion = pedir_texto("Identificacion: ")
    nombre = pedir_texto("Nombre: ")
    email = pedir_texto("Email: ")

    try:
        usuario = Usuario(identificacion, nombre, email)
        registrado = restaurante.registrar_usuario(usuario)

        if registrado:
            print("Usuario registrado correctamente.")
        else:
            print("La identificación ya se encuentra registrada.")

    except ValueError as error:
        print(error)


def listar_usuarios(restaurante: Restaurante) -> None:
    print("\n--- Listar Usuarios ---")

    usuarios = restaurante.listar_usuarios()

    if len(usuarios) == 0:
        print("No existen usuarios registrados")
        return

    for indice, usuario in enumerate(usuarios, start=1):
        print(f"{indice}. {usuario}")


def mostrar_categorias(restaurante: Restaurante) -> None:
    print("\n--- Mostrar Categorias ---")

    categorias = restaurante.obtener_categorias()

    if len(categorias) == 0:
        print("No existen categorias registradas.")
        return

    for indice, categoria in enumerate(sorted(categorias), start=1):
        print(f"{indice}. {categoria}")


def ejecutar_menu() -> None:
    ruta_productos = (
        Path(__file__).resolve().parent
        / "datos"
        / "productos.json"
    )

    archivo_servicio = ArchivoServicio(str(ruta_productos))
    restaurante = Restaurante()

    productos = archivo_servicio.cargar_productos()
    restaurante.cargar_productos(productos)

    opciones = {
        "1": lambda: registrar_producto(restaurante, archivo_servicio),
        "2": lambda: buscar_producto(restaurante),
        "3": lambda: actualizar_producto(restaurante, archivo_servicio),
        "4": lambda: eliminar_producto(restaurante, archivo_servicio),
        "5": lambda: listar_productos(restaurante),
        "6": lambda: registrar_usuario(restaurante),
        "7": lambda: listar_usuarios(restaurante),
        "8": lambda: mostrar_categorias(restaurante),
    }

    while True:
        mostrar_menu()

        opcion = pedir_texto("Seleccione una opcion: ")

        if opcion == "0":
            print("¡Gracias por su visita! Vuelva pronto a Restaurante App")
            break

        accion = opciones.get(opcion)

        if accion is None:
            print("Opcion invalida.")
        else:
            accion()


if __name__ == "__main__":
    ejecutar_menu()