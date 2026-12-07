import os
import re
from pathlib import Path


contactPath = Path(__file__).with_name("friendsContact.txt")
codificarEsp = "latin-1"


def abrirArchivo(ruta):
    # rw
    return open(
        ruta, "r+", encoding=codificarEsp,
        opener=lambda ruta, flags: os.open(ruta, flags | os.O_CREAT),
    )


def convertirNumero(texto: str) -> int:
    # convierte el num.ingresado
    mensajeErrorNum = "El número ingresado debe ser un entero"
    if re.fullmatch(r"[+-]?\d+", texto) is None:
        raise ValueError(mensajeErrorNum)

    try:
        numero = int(texto)
    except ValueError:
        raise ValueError(mensajeErrorNum) from None

    if not -(2**63) <= numero < 2**63:
        raise ValueError("El número ingresado está fuera del rango de un entero de 64 bits.")

    return numero


def separarContacto(linea):
    #separar nombre y num
    partes = linea.removesuffix("\n").split("!")
    if len(partes) < 2:
        raise ValueError("Hay un contacto sin el separador ! en el archivo de texto")
    nombre = partes[0]
    numero = convertirNumero(partes[1])
    return nombre, numero
