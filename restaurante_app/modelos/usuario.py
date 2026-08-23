class Usuario:
    def __init__(self, identificacion: str, nombre: str, email: str) -> None:
        self.identificacion = identificacion
        self.nombre = nombre
        self.email = email

    @property
    def identificacion(self) -> str:
        return self._identificacion

    @identificacion.setter
    def identificacion(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La identificacion no puede estar vacia.")
        self._identificacion = valor.strip()

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre no puede estar vacio.")
        self._nombre = valor.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El email no puede estar vacio.")
        self._email = valor.strip()

    def mostrar_informacion(self) -> str:
        return f"Usuario: {self.nombre}, Identificacion: {self.identificacion}, Email: {self.email}"

    def __str__(self) -> str:
        return self.mostrar_informacion()