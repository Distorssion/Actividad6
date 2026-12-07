from tempfile import TemporaryFile

from funcArchivo import convertirNumero
from funcArchivo import abrirArchivo
from funcArchivo import separarContacto
from funcArchivo import contactPath
from funcArchivo import codificarEsp


class UpdateContact:
    def actualizar(nombreBuscado, numeroIngresado, ruta=contactPath):
        numeroNuevo = convertirNumero(numeroIngresado)

        with abrirArchivo(ruta) as archivo:
            encontrado = False
            for linea in archivo:
                nombre, numero = separarContacto(linea)
                if nombre == nombreBuscado or numero == numeroNuevo:
                    encontrado = True
                    break

            if not encontrado:
                return False

            with TemporaryFile(mode="w+", encoding=codificarEsp) as temporal:
                archivo.seek(0)
                for linea in archivo:
                    nombre = linea[:linea.index("!")] #detecta por ! entre nombre y num
                    if nombre == nombreBuscado:
                        linea = f"{nombre}!{numeroNuevo}"
                    temporal.write(linea.removesuffix("\n") + "\n")

                archivo.seek(0)
                temporal.seek(0)
                for linea in temporal:
                    archivo.write(linea)
                archivo.truncate()

        return True
