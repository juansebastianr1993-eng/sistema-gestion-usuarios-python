# 📋 Sistema de Gestión de Usuarios

Aplicación de consola en Python 3 para registrar, consultar y administrar usuarios mediante archivos de texto. Incluye validación de datos, manejo de errores y separación automática de registros válidos e inválidos.

Proyecto elaborado por:
- Juan Sebastián Restrepo.
- John Alexander Prieto.

---
## 🗂 Estructura del proyecto

```
📁 proyecto/
├── usuarios.py               # Programa principal
├── usuarios.txt              # Base de datos de usuarios (se genera al ejecutar)
├── usuarios_con_errores.txt  # Archivo de prueba con registros inválidos
├── usuarios_validos.txt      # Generado por el reto 4
├── errores.txt               # Generado por el reto 4
├── .gitignore
└── README.md
```

---
## Menú de opciones

```
╔════════════════════════════╗
║   SISTEMA DE USUARIOS      ║
╠════════════════════════════╣
║ 1. Registrar usuario       ║
║ 2. Mostrar usuarios        ║
║ 3. Buscar usuario          ║
║ 4. Separar válidos/errores ║
║ 5. Eliminar usuario        ║
║ 6. Ordenar lista           ║
║ 8. Salir                   ║
╚════════════════════════════╝
```

---
## Formato del archivo de datos

Cada línea representa un usuario con tres campos separados por coma:

```
nombre,edad,fecha_hora
```

**Ejemplo:**

```
Carlos,25,2025-06-12 14:30:05
Ana,30,2025-06-12 14:31:40
Pedro,22,2025-06-13 09:15:22
```

---

## Validaciones

| Campo  | Regla                              |
|--------|------------------------------------|
| Nombre | No puede estar vacío               |
| Edad   | Debe ser un número entero          |
| Edad   | No puede ser negativa              |
| Nombre | No puede repetirse (sin duplicados)|

---

## Errores capturados

| Excepción          | Cuándo ocurre                                      |
|--------------------|----------------------------------------------------|
| `ValueError`       | La edad ingresada no es numérica                   |
| `FileNotFoundError`| El archivo no existe al intentar leerlo            |
| `PermissionError`  | No hay permisos para leer o escribir el archivo    |
| `Exception`        | Cualquier otro error inesperado                    |

---

## Descripción de funciones

### `registrar_usuario()`
Solicita nombre y edad, valida los datos y guarda el registro con fecha y hora exacta de creación. Rechaza nombres duplicados.

### `mostrar_usuarios()`
Lista todos los usuarios del archivo. Si una línea tiene formato incorrecto, la reporta sin detener el programa y continúa con las demás. Al final muestra el total de usuarios y la edad promedio.

### `buscar_usuario()`
Busca un usuario por nombre (sin distinguir mayúsculas/minúsculas) y muestra sus datos completos.

### `separar_registros()`
Lee un archivo con posibles errores y genera dos archivos de salida:
- `usuarios_validos.txt` → registros correctos
- `errores.txt` → registros inválidos con el motivo del error

### `eliminar_usuario()`
Elimina un usuario del archivo por su nombre.

### `ordenar_usuarios()`
Muestra la lista ordenada por nombre o por edad, a elección.

---
## Archivo de prueba con errores

El archivo `usuarios_con_errores.txt` contiene registros de distintos tipos para probar el reto 4:

| Línea            | Error                  |
|------------------|------------------------|
| `Ana,treinta`    | Edad no numérica       |
| `,40`            | Nombre vacío           |
| `Lucía,-5`       | Edad negativa          |
| `Juan`           | Formato incorrecto     |
| `,`              | Nombre vacío + sin edad|
| `Roberto,abc`    | Edad no numérica       |

Para procesarlo, selecciona la opción **4** del menú e ingresa `usuarios_con_errores.txt`.

---

## Funcionalidades extra implementadas

- Conteo total de usuarios al listar
- Edad promedio calculada automáticamente
- Eliminación de usuarios por nombre
- Ordenamiento por nombre o por edad

---

## Módulos utilizados

| Módulo     | Uso                                          |
|------------|----------------------------------------------|
| `datetime` | Registrar fecha y hora de creación de usuario|

---