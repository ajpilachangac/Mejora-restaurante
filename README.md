# Restaurante App v2 — JoelFood

## Jerarquía de clases

```
Producto
└── Bebida
```

`Cliente` y `Restaurante` no forman parte de esta jerarquía: `Cliente` es
una clase independiente y `Restaurante` es la clase de servicio que
coordina todo el sistema.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py      # Clase base Producto
│   ├── bebida.py        # Clase hija Bebida
│   └── cliente.py       # Clase Cliente
├── servicios/
│   ├── __init__.py
│   └── restaurante.py   # Clase de servicio Restaurante
├── main.py               # Punto de arranque y menú interactivo
└── README.md
```

## Responsabilidad de cada clase

### `Producto` (modelos/producto.py)
Representa los datos comunes de cualquier producto: `codigo`, `nombre`,
`categoria` y `precio` (encapsulado mediante `obtener_precio()` y
`cambiar_precio()`, con validación de que sea mayor a cero). Define
`mostrar_informacion() -> str`, método que las clases hijas pueden
sobrescribir.

### `Bebida` (modelos/bebida.py)
Hereda de `Producto` mediante `super().__init__(...)` y agrega dos
atributos propios: `tamano` (pequeño/mediano/grande) y `tipo_envase`
(vidrio/plástico/lata). Sobrescribe `mostrar_informacion()` para incluir
esta información adicional.

### `Cliente` (modelos/cliente.py)
Clase independiente encargada únicamente de representar los datos de un
cliente: `identificacion`, `nombre` y `correo`. También implementa
`mostrar_informacion() -> str`.

### `Restaurante` (servicios/restaurante.py)
Clase de servicio que administra:
- Una **única colección de productos** (`List[Producto]`), en la que se
  almacenan tanto objetos `Producto` como `Bebida`, sin distinguir su tipo
  concreto.
- Una colección de clientes (`List[Cliente]`).

Métodos principales:
- `registrar_producto(producto: Producto) -> bool`: registra un producto o
  una bebida, validando que el código no esté repetido.
- `registrar_cliente(cliente: Cliente) -> bool`: registra un cliente,
  validando que la identificación no esté repetida.
- `listar_productos() -> List[str]`: recorre la colección y llama a
  `mostrar_informacion()` de cada objeto (polimorfismo), sin preguntar si
  es `Producto` o `Bebida`.
- `listar_clientes() -> List[str]`: recorre la colección de clientes.

### `main.py`
Contiene únicamente la interacción con el usuario: muestra el menú,
solicita los datos con `input()`, crea los objetos (`Producto`, `Bebida`
o `Cliente`) y llama a los métodos del servicio `Restaurante`. No accede
ni administra directamente ninguna lista interna.

## Menú interactivo

```
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Registrar bebida
3. Registrar cliente
----------------------------------------
4. Listar productos
5. Listar clientes
----------------------------------------
6. Salir
```

El programa permanece en ejecución hasta que el usuario selecciona la
opción **6. Salir**.

## Flujo del sistema

```
Usuario selecciona una opción
        ↓
main.py solicita los datos
        ↓
Se crea un objeto Producto, Bebida o Cliente
        ↓
Restaurante procesa el registro (valida duplicados)
        ↓
El objeto se almacena en la colección correspondiente
        ↓
main.py presenta el resultado
```

## Cómo ejecutar el programa

1. Asegúrate de tener **Python 3** instalado.
2. Desde una terminal, ubícate en la carpeta `restaurante_app/`:
   ```bash
   cd restaurante_app
   ```
3. Ejecuta el programa:
   ```bash
   python3 main.py
   ```
   (En Windows puede ser `python main.py`).
4. Sigue las instrucciones del menú para registrar productos, bebidas y
   clientes, o para listarlos.

## Ejemplo de uso

```
Seleccione una opción: 1
--- Registrar producto ---
Código: P001
Nombre: Llapingacho
Categoría: Platillo
Precio: 4.50
Producto 'Llapingacho' registrado correctamente.

Seleccione una opción: 2
--- Registrar bebida ---
Código: B001
Nombre: Jugo de naranja
Categoría: Bebida
Precio: 1.75
Tamaño (pequeño/mediano/grande): mediano
Tipo de envase (vidrio/plástico/lata): plástico
Bebida 'Jugo de naranja' registrada correctamente.

Seleccione una opción: 4
--- Productos registrados ---
Código: P001 | Nombre: Llapingacho | Categoría: Platillo | Precio: $4.50
Código: B001 | Nombre: Jugo de naranja | Categoría: Bebida | Precio: $1.75 | Tamaño: mediano | Envase: plástico
```

Nótese que ambos productos se listan con el **mismo método**
`mostrar_informacion()`, pero cada uno presenta su propia información
(polimorfismo).

## Conceptos de POO y buenas prácticas aplicados

- **Responsabilidad única:** cada clase tiene una única razón de cambio
  (`Producto`/`Bebida` representan datos y su propia presentación,
  `Cliente` representa datos de cliente, `Restaurante` administra
  colecciones y validaciones, `main.py` solo interactúa con el usuario).
- **Herencia coherente:** `Bebida` extiende `Producto` porque una bebida
  **es un** producto; no se fuerza herencia entre clases sin relación
  válida (`Cliente` no hereda de nada).
- **Polimorfismo sin condicionales por tipo:** `Restaurante` administra
  una sola lista de `Producto` y, al listar, invoca
  `mostrar_informacion()` sin preguntar si el objeto es `Producto` o
  `Bebida`.
- **Encapsulación:** el precio de un producto es privado y solo se
  accede o modifica mediante métodos con validación.
- **Validaciones de negocio:** no se permiten códigos de producto ni
  identificaciones de cliente duplicados.
- **Anotaciones de tipos:** todos los constructores, métodos y funciones
  usan *type hints* (`str`, `float`, `bool`, `List[...]`, etc.).
