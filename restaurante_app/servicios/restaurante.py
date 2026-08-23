from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    def __init__(self) -> None:
        self._productos: list[Producto] = []
        self._usuarios: list[Usuario] = []

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo) is None:
            self._productos.append(producto)
            return True
        return False

    def buscar_producto(self, codigo: str) -> Producto | None:
        codigo = codigo.strip()

        for producto in self._productos:
            if producto.codigo == codigo:
                return producto
        return None


    def actualizar_producto(self, codigo: str, nuevo_producto: Producto) -> bool:
        producto = self.buscar_producto(codigo)

        if producto is not None:
           producto.nombre = nuevo_producto.nombre
           producto.precio = nuevo_producto.precio
           producto.categoria = nuevo_producto.categoria
           return True
        return False


    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)

        if producto is not None:
           self._productos.remove(producto)
           return True
        return False


    def listar_productos(self) -> list[Producto]:
        return self._productos.copy()


    def obtener_categorias(self) -> set[str]:
        categorias: set[str] = set()
        
        for producto in self._productos:
            categorias.add(producto.categoria)
        return categorias


    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is None:
            self._usuarios.append(usuario)
            return True
        return False

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        identificacion = identificacion.strip()
        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario
        return None


    def listar_usuarios(self) -> list[Usuario]:
        return self._usuarios.copy()


    def cargar_productos(self, productos: list[Producto]) -> None:
        self._productos = productos