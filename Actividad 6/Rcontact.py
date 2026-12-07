#from funcArchivo import convertirNumero
from Contacto import Contacto
from funcArchivo import abrirArchivo
from funcArchivo import separarContacto
from funcArchivo import contactPath


class ReadContact:
    
    def listar(ruta=contactPath) -> list[Contacto]:
        contactos = []
        with abrirArchivo(ruta) as archivo:
            for linea in archivo:
                nombre, numero = separarContacto(linea)
                contactos.append(Contacto(nombre, numero))
        return contactos
