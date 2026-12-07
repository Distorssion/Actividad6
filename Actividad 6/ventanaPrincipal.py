import tkinter as tki

from ventanaCreate import VentanaCreate
from ventanaDelete import VentanaDelete
from ventanaRead import VentanaRead
from ventanaUpdate import VentanaUpdate
from tkinter import font

class VentanaPrincipal(tki.Tk):
    def __init__(self):
        super().__init__()
        self.title("Contactos")
        self.geometry("300x400")
        self.inicio()

    def inicio(self):


        negrita = font.Font(family="Helvetica", size=10, weight="bold")
        self.cursiva = font.Font(family="Helvetica", size=10, slant="italic", weight = "bold")
                         
        tituloPPAL =  tki.Label(self,text = " Sistema de contactos ", anchor = "center", font = self.cursiva,borderwidth = "1", relief = "solid")
        tituloPPAL.place(x= 80, y=10)
        barraMenu = tki.Menu(self)
        menuContactos = tki.Menu(barraMenu, tearoff=False)
        menuContactos.add_command(label = "Agregar contactos", command = (self.opCreate))
        menuContactos.add_command(label = "Ver contactos", command = (self.opRead))
        menuContactos.add_command(label = "Actualizar contactos", command = (self.opUpdate))
        menuContactos.add_command(label = "Eliminar contactos", command = (self.opDelete))
        barraMenu.add_cascade(label="Menú", menu=menuContactos)
        self.config(menu=barraMenu)

        self.iconImg = tki.PhotoImage(file="menuPPAL.png").subsample(10, 10) 
        contactosppal = tki.Label(self, image=self.iconImg) 
        contactosppal.place(x=100, y=50)


        aggCboton = tki.Button(self,text="Agregar contactos", command = self.opCreate)
        aggCboton.place(x = 45, y = 180, width = 210, height = 30)
        readCboton = tki.Button(self, text = "Ver contactos", command = self.opRead)
        readCboton.place(x = 45, y=220, width = 210, height = 30)
        updCboton = tki.Button(self, text="Actualizar contactos", command=self.opUpdate)
        updCboton.place(x = 45, y=260, width = 210, height = 30)
        delCboton = tki.Button(self, text="Eliminar contactos", command = self.opDelete)
        delCboton.place(x = 45, y= 300, width = 210, height = 30)

        closeW = tki.Button(self, text="Cerrar", command=self.destroy)
        closeW.place(x=90, y=350, width=100, height=27)

    def opCreate(self):
        VentanaCreate(self)

    def opRead(self):
        VentanaRead(self)

    def opUpdate(self):
        VentanaUpdate(self)

    def opDelete(self):
        VentanaDelete(self)
