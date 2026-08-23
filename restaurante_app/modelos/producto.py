class Producto:
    def __init__(self, nombre: str, codigo: str, precio: float, categoria: str) -> None:
        self.nombre = nombre
        self.codigo = codigo
        self.precio = precio
        self.categoria = categoria

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, value: str) -> None:
        if not value:
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = value

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, value: str) -> None:
        if not value:
            raise ValueError("El código no puede estar vacío.")
        self._codigo = value

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, value: float) -> None:
        if value <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self._precio = value

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, value: str) -> None:
        if not value:
            raise ValueError("La categoría no puede estar vacía.")
        self._categoria = value

    def __str__(self) -> str:
        return (
            f"Producto: {self.nombre}, Código: {self.codigo}, "
            f"Precio: ${self.precio:.2f}, Categoría: {self.categoria}"
        )

    def to_dict(self) -> dict:
        return {
            "nombre": self.nombre,
            "codigo": self.codigo,
            "precio": self.precio,
            "categoria": self.categoria
        }