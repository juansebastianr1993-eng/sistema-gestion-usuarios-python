"""
Sistema de Gestión de Usuarios
Manejo de archivos de texto, validación de datos y captura de errores.

Proyecto elaborado por:
- Juan Sebastián Restrepo 
- John Alexander Prieto. 
"""

from datetime import datetime

# Constantes
ARCHIVO          = "usuarios.txt"
ARCHIVO_VALIDOS  = "usuarios_validos.txt"
ARCHIVO_ERRORES  = "errores.txt"

def _leer_lineas():
    """
    Lee todas las líneas del archivo principal.
    Retorna una lista de strings o lanza la excepción correspondiente.
    """
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return f.readlines()

def _validar_linea(linea, numero):
    partes = linea.strip().split(",")

    # Debe tener al menos nombre y edad (puede tener fecha como tercer campo)
    if len(partes) < 2:
        return False, "", 0, f"Línea {numero}: formato incorrecto → '{linea.strip()}'"

    nombre = partes[0].strip()
    edad_str = partes[1].strip()

    if nombre == "":
        return False, "", 0, f"Línea {numero}: nombre vacío → '{linea.strip()}'"

    try:
        edad = int(edad_str)
    except ValueError:
        return False, "", 0, f"Línea {numero}: edad no numérica → '{linea.strip()}'"

    if edad < 0:
        return False, "", 0, f"Línea {numero}: edad negativa → '{linea.strip()}'"

    return True, nombre, edad, ""


def _nombre_existe(nombre_buscado):
    """
    Devuelve True si el nombre ya existe en el archivo (sin distinguir mayúsculas).
    """
    try:
        lineas = _leer_lineas()
    except FileNotFoundError:
        return False   # El archivo aún no existe → no hay duplicados
    except Exception:
        return False

    for linea in lineas:
        partes = linea.strip().split(",")
        if partes and partes[0].strip().lower() == nombre_buscado.lower():
            return True
    return False


def registrar_usuario():
    """
    Pide nombre y edad, valida los datos y los guarda en el archivo.
    Reto 2: evita duplicados.
    Reto 5: agrega fecha y hora de creación.
    """
    try:
        nombre = input("Ingrese el nombre del usuario: ").strip()
        if nombre == "":
            print("El nombre no puede estar vacío.")
            return

        # Reto 2 — Evitar duplicados
        if _nombre_existe(nombre):
            print(f"Ya existe un usuario con el nombre '{nombre}'. No se registró de nuevo.")
            return

        edad = int(input("Ingrese la edad del usuario: "))
        if edad < 0:
            print("La edad no puede ser negativa.")
            return

        # Reto 5 — Fecha y hora de creación
        fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(ARCHIVO, "a", encoding="utf-8") as archivo:
            archivo.write(f"{nombre},{edad},{fecha_hora}\n")

        print(f"Usuario '{nombre}' registrado exitosamente el {fecha_hora}.")

    except ValueError:
        print("La edad debe ser un número entero.")
    except PermissionError:
        print("No se tienen permisos para escribir en el archivo.")
    except Exception as error:
        print(f"Ocurrió un error inesperado: {error}")

def mostrar_usuarios():
    """
    Lee el archivo y muestra todos los usuarios registrados.
    Reto 3: valida cada línea y reporta las que tienen formato incorrecto.
    Reto extra: muestra el total de usuarios y la edad promedio.
    """
    try:
        lineas = _leer_lineas()

        if not lineas:
            print("ℹ  No hay usuarios registrados.")
            return

        print("\n╔══════════════════════════════════════════════════════╗")
        print("║              USUARIOS REGISTRADOS                    ║")
        print("╚══════════════════════════════════════════════════════╝")

        total    = 0
        suma_edades = 0

        for i, linea in enumerate(lineas, start=1):
            if linea.strip() == "":
                continue   # Ignorar líneas en blanco

            valida, nombre, edad, motivo = _validar_linea(linea, i)

            if not valida:
                # Reto 3 — Informar línea mal formada y continuar
                print(f" [Línea {i} con error] {motivo}")
                continue

            # Mostrar fecha si existe
            partes = linea.strip().split(",")
            fecha  = partes[2] if len(partes) >= 3 else "sin fecha"

            print(f" Nombre: {nombre:<20} Edad: {edad:<5} Creado: {fecha}")
            total       += 1
            suma_edades += edad

        if total == 0:
            print("ℹ  No se encontraron registros válidos.")
        else:
            promedio = suma_edades / total
            print(f"\n  Total de usuarios: {total}")
            print(f"  Edad promedio    : {promedio:.1f} años")

    except FileNotFoundError:
        print("ℹ  No se encontró el archivo de usuarios. Registre al menos un usuario primero.")
    except PermissionError:
        print("No se tienen permisos para leer el archivo.")
    except Exception as error:
        print(f"Ocurrió un error inesperado: {error}")


# ─────────────────────────────────────────────
# Parte 2 — Retos de mejora
# ─────────────────────────────────────────────

# Reto 1 — Buscar usuario por nombre
def buscar_usuario():
    """
    Busca un usuario por nombre y muestra sus datos.
    Si no existe, muestra un mensaje amigable.
    """
    try:
        nombre_buscado = input("Ingrese el nombre a buscar: ").strip()
        if nombre_buscado == "":
            print("El nombre no puede estar vacío.")
            return

        lineas     = _leer_lineas()
        encontrado = False

        for i, linea in enumerate(lineas, start=1):
            valida, nombre, edad, _ = _validar_linea(linea, i)
            if not valida:
                continue
            if nombre.lower() == nombre_buscado.lower():
                partes = linea.strip().split(",")
                fecha  = partes[2] if len(partes) >= 3 else "sin fecha"
                print(f"\nUsuario encontrado:")
                print(f"   Nombre : {nombre}")
                print(f"   Edad   : {edad}")
                print(f"   Creado : {fecha}")
                encontrado = True
                break   # Los nombres son únicos (reto 2)

        if not encontrado:
            print(f"ℹ  No se encontró ningún usuario con el nombre '{nombre_buscado}'.")

    except FileNotFoundError:
        print("ℹ  No se encontró el archivo de usuarios.")
    except PermissionError:
        print("No se tienen permisos para leer el archivo.")
    except Exception as error:
        print(f"Ocurrió un error inesperado: {error}")


# Reto 4 — Separar registros buenos y malos de un archivo con errores
def separar_registros():
    """
    Lee un archivo de entrada con posibles errores y genera dos archivos:
      - usuarios_validos.txt  → registros correctos
      - errores.txt           → registros con problemas y el motivo
    """
    try:
        archivo_entrada = input(
            f"Nombre del archivo a procesar (Enter para usar '{ARCHIVO}'): "
        ).strip()
        if archivo_entrada == "":
            archivo_entrada = ARCHIVO

        with open(archivo_entrada, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        validos   = []
        invalidos = []

        for i, linea in enumerate(lineas, start=1):
            if linea.strip() == "":
                continue

            valida, nombre, edad, motivo = _validar_linea(linea, i)

            if valida:
                validos.append(linea.strip())
            else:
                # Guardamos la línea original + motivo del error
                invalidos.append(f"{linea.strip()} → {motivo}")

        with open(ARCHIVO_VALIDOS, "w", encoding="utf-8") as fv:
            for reg in validos:
                fv.write(reg + "\n")

        with open(ARCHIVO_ERRORES, "w", encoding="utf-8") as fe:
            for reg in invalidos:
                fe.write(reg + "\n")

        print(f"\nProceso completado:")
        print(f"   Registros válidos  : {len(validos)}  → guardados en '{ARCHIVO_VALIDOS}'")
        print(f"   Registros inválidos: {len(invalidos)} → guardados en '{ARCHIVO_ERRORES}'")

    except FileNotFoundError:
        print(f"No se encontró el archivo '{archivo_entrada}'.")
    except PermissionError:
        print("No se tienen permisos para leer o escribir archivos.")
    except Exception as error:
        print(f"Ocurrió un error inesperado: {error}")


# Retos opcionales
def eliminar_usuario():
    """
    Elimina un usuario del archivo por su nombre.
    """
    try:
        nombre_eliminar = input("Ingrese el nombre del usuario a eliminar: ").strip()
        if nombre_eliminar == "":
            print("El nombre no puede estar vacío.")
            return

        lineas     = _leer_lineas()
        nuevas     = []
        eliminado  = False

        for i, linea in enumerate(lineas, start=1):
            valida, nombre, _, _ = _validar_linea(linea, i)
            if valida and nombre.lower() == nombre_eliminar.lower():
                eliminado = True
                # No la agregamos → queda eliminada
            else:
                nuevas.append(linea)

        if not eliminado:
            print(f"ℹ  No se encontró ningún usuario con el nombre '{nombre_eliminar}'.")
            return

        with open(ARCHIVO, "w", encoding="utf-8") as f:
            f.writelines(nuevas)

        print(f"Usuario '{nombre_eliminar}' eliminado correctamente.")

    except FileNotFoundError:
        print("ℹ  No se encontró el archivo de usuarios.")
    except PermissionError:
        print("No se tienen permisos para modificar el archivo.")
    except Exception as error:
        print(f"Ocurrió un error inesperado: {error}")


def ordenar_usuarios():
    """
    Muestra la lista de usuarios ordenada por nombre o por edad.
    """
    try:
        criterio = input("Ordenar por: (1) Nombre  (2) Edad → ").strip()
        if criterio not in ("1", "2"):
            print("Opción no válida.")
            return

        lineas   = _leer_lineas()
        usuarios = []

        for i, linea in enumerate(lineas, start=1):
            valida, nombre, edad, _ = _validar_linea(linea, i)
            if valida:
                partes = linea.strip().split(",")
                fecha  = partes[2] if len(partes) >= 3 else "sin fecha"
                usuarios.append((nombre, edad, fecha))

        if not usuarios:
            print("ℹ  No hay usuarios válidos para ordenar.")
            return

        if criterio == "1":
            usuarios.sort(key=lambda u: u[0].lower())
            titulo = "por NOMBRE"
        else:
            usuarios.sort(key=lambda u: u[1])
            titulo = "por EDAD"

        print(f"\n  Lista ordenada {titulo}:")
        for nombre, edad, fecha in usuarios:
            print(f" {nombre:<20} {edad:<5} {fecha}")

    except FileNotFoundError:
        print("ℹ  No se encontró el archivo de usuarios.")
    except PermissionError:
        print("No se tienen permisos para leer el archivo.")
    except Exception as error:
        print(f"Ocurrió un error inesperado: {error}")


# Menú principal
def menu():
    opcion = ""
    while opcion != "8":
        print("\n╔════════════════════════════╗")
        print("║   SISTEMA DE USUARIOS      ║")
        print("╠════════════════════════════╣")
        print("║ 1. Registrar usuario       ║")
        print("║ 2. Mostrar usuarios        ║")
        print("║ 3. Buscar usuario          ║")
        print("║ 4. Separar válidos/errores ║")
        print("║ 5. Eliminar usuario        ║")
        print("║ 6. Ordenar lista           ║")
        print("║ 8. Salir                   ║")
        print("╚════════════════════════════╝")

        opcion = input("Seleccione una opción: ").strip()

        if   opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            mostrar_usuarios()
        elif opcion == "3":
            buscar_usuario()
        elif opcion == "4":
            separar_registros()
        elif opcion == "5":
            eliminar_usuario()
        elif opcion == "6":
            ordenar_usuarios()
        elif opcion == "8":
            print("Programa finalizado. ¡Hasta luego!")
        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    menu()