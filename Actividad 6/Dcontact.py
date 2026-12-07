from tempfile import TemporaryFile

from funcArchivo import abrirArchivo
from funcArchivo import separarContacto
from funcArchivo import contactPath
from funcArchivo import codificarEsp


class DeleteContact:
    def eliminar(nombreBuscado, ruta=contactPath):
        with abrirArchivo(ruta) as archivo:
            encontrado = False
            for linea in archivo:
                nombre, _ = separarContacto(linea)
                if nombre == nombreBuscado:
                    encontrado = True
                    break

            if not encontrado:
                return False

            with TemporaryFile(mode="w+", encoding=codificarEsp) as temporal:
                archivo.seek(0)
                for linea in archivo:
                    nombre = linea[:linea.index("!")]
                    if nombre == nombreBuscado:
                        continue
                    temporal.write(linea.removesuffix("\n") + "\n")

                archivo.seek(0)
                temporal.seek(0)
                for linea in temporal:
                    archivo.write(linea)
                archivo.truncate()

        return True