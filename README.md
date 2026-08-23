# restaurante_app - Semana 10

## Nombre del estudiante

Alison Dayana Andrango Nieto

## Descripción del proyecto

Este proyecto corresponde a la Semana 10 de la asignatura de Programación Orientada a Objetos. Se continuó trabajando sobre el proyecto `restaurante_app` desarrollado en las semanas anteriores.

En esta semana se incorporó el manejo de archivos, excepciones y persistencia de productos mediante un archivo JSON. De esta manera, los productos registrados ya no se mantienen solamente mientras el programa está abierto, sino que pueden guardarse y recuperarse cuando la aplicación se vuelve a ejecutar.

El sistema permite registrar, buscar, actualizar, eliminar y listar productos. También permite registrar y listar usuarios, aunque los usuarios solamente se mantienen durante la ejecución del programa, ya que la persistencia en esta semana se aplica únicamente a los productos.

## Estructura del proyecto

```text
restaurante_app/
├── datos/
│   └── productos.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
└── main.py
README.md
```

## Responsabilidad de los componentes

### Producto

La clase `Producto` representa los productos del restaurante. Contiene los datos de nombre, código, precio y categoría, además de sus respectivas validaciones.

También cuenta con el método `to_dict()`, que permite convertir un producto a un diccionario para poder guardarlo en formato JSON.

### Usuario

La clase `Usuario` representa a las personas registradas en el sistema. Contiene la identificación, nombre y correo electrónico, junto con sus validaciones.

En esta semana los usuarios no se guardan en el archivo JSON.

### Restaurante

La clase `Restaurante` se encarga de administrar las colecciones de productos y usuarios.

En los productos permite realizar operaciones como registrar, buscar, actualizar, eliminar, listar y obtener las categorías. También se encarga de administrar los usuarios registrados.

### ArchivoServicio

La clase `ArchivoServicio` se encarga de la lectura y escritura del archivo `productos.json`.

Para guardar los productos utiliza `with open()`, `json.dump()` y codificación UTF-8. Para cargar la información utiliza `json.load()` y posteriormente reconstruye cada registro como un objeto `Producto`.

### main.py

El archivo `main.py` es el punto de inicio del programa. Se encarga de mostrar el menú, solicitar los datos mediante `input()` y coordinar las operaciones.

Al iniciar el programa se cargan los productos almacenados en el archivo JSON. Cuando se registra, actualiza o elimina un producto correctamente, se solicita a `ArchivoServicio` que guarde nuevamente la colección.

## Persistencia mediante JSON

La persistencia de los productos se realiza mediante el archivo:

```text
datos/productos.json
```

Los objetos `Producto` se convierten en diccionarios mediante `to_dict()` y luego se guardan como una lista de registros utilizando `json.dump()`.

Cuando el programa vuelve a ejecutarse, `ArchivoServicio` utiliza `json.load()` para recuperar la información. Después, cada registro válido se utiliza para crear nuevamente un objeto `Producto`.

De esta manera, el programa continúa trabajando con objetos `Producto` durante su ejecución y el archivo JSON solamente se utiliza para almacenar y recuperar la información.

## Flujo de carga

El proceso de carga funciona de la siguiente manera:

```text
Inicio del programa
       ↓
Se crea ArchivoServicio
       ↓
Se lee productos.json
       ↓
Se recupera la información con json.load()
       ↓
Se validan los registros
       ↓
Se crean nuevamente los objetos Producto
       ↓
Los productos se cargan en Restaurante
       ↓
El programa continúa normalmente
```

## Flujo de guardado

Cuando se realiza una operación que modifica los productos:

```text
Registrar, actualizar o eliminar producto
       ↓
Restaurante modifica la colección
       ↓
Se obtiene la lista actual de productos
       ↓
ArchivoServicio convierte los productos a diccionarios
       ↓
Se utiliza json.dump()
       ↓
Se actualiza productos.json
```

## Manejo de excepciones

Se utilizaron excepciones específicas para controlar diferentes situaciones que pueden presentarse al trabajar con archivos y datos.

* `FileNotFoundError`: permite iniciar el programa con una lista vacía cuando todavía no existe el archivo.
* `json.JSONDecodeError`: controla el caso en que el archivo exista, pero tenga un formato JSON incorrecto.
* `PermissionError`: controla problemas relacionados con los permisos para leer o escribir el archivo.
* `KeyError`: permite detectar registros que no tengan alguna de las claves necesarias para reconstruir un producto.
* `ValueError`: se utiliza para controlar datos inválidos según las validaciones de `Producto`.

De esta manera, un registro incorrecto no provoca que todo el programa se cierre innecesariamente.

## Ejecución del programa

Para ejecutar el proyecto se debe ingresar a la carpeta del proyecto y ejecutar `main.py`.

```text
python restaurante_app/main.py
```

También se puede ejecutar directamente desde el entorno de desarrollo utilizado para programar el proyecto.

## Comprobación de la persistencia

Para comprobar que la persistencia funciona correctamente se realizaron varias pruebas.

Primero se registraron varios productos mediante el menú. Después se realizó una búsqueda, una actualización y una eliminación de productos.

Los productos que permanecieron registrados fueron guardados en `datos/productos.json`.

Luego se cerró completamente el programa y se volvió a ejecutar. Al seleccionar la opción de listar productos, los productos registrados anteriormente aparecieron nuevamente sin tener que ingresarlos otra vez.

También se comprobó que el producto eliminado no volviera a aparecer después de reiniciar el programa.

Con esta prueba se verificó que los productos se guardan correctamente en el archivo JSON y pueden recuperarse al iniciar nuevamente la aplicación.
