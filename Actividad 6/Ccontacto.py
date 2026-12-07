from funcArchivo import convertirNumero
from funcArchivo import abrirArchivo
from funcArchivo import separarContacto
from funcArchivo import contactPath


class CreateContact:
    
    def nuevoContacto(Cnombre: str, Cnumero: str, ruta=contactPath):
        numeroNuevo = convertirNumero(Cnumero)
        if any(not caracter.isalpha() and caracter != " " for caracter in Cnombre):
            raise ValueError("El nombre solo puede contener letras y/o espacios.")

        with abrirArchivo(ruta) as archivo:
            for linea in archivo:
                nombre, numero = separarContacto(linea)
                if nombre == Cnombre or numero == numeroNuevo:
                    return False

            archivo.write(f"{Cnombre}!{numeroNuevo}\n")
        return True
