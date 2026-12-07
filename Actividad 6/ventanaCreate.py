import tkinter as tki
from tkinter import messagebox
from tkinter import font

from Ccontacto import CreateContact


class VentanaCreate(tki.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Agregar contacto")
        self.geometry("620x200")
        self.inicio()

    def inicio(self):
        negrita = font.Font(family="Helvetica", size=10, weight="bold")
        self.cursiva = font.Font(family="Helvetica", size=10, slant="italic", weight = "bold")
        tituloAgg =  tki.Label(self,text = "Agregar un contacto ", anchor = "center", font = self.cursiva,borderwidth = "1", relief = "solid")
        tituloAgg.place(x = 200, y = 10 )
        

        namelbl = tki.Label(self, text="Nombre del contacto:", anchor="w")
        namelbl.place(x=20, y=60, width=145, height=25)
        self.campoNombre = tki.Entry(self)
        self.campoNombre.place(x=160, y=60, width=210, height=25)

        numlbl = tki.Label(self, text="Número de teléfono:", anchor="w")
        numlbl.place(x=20, y=85, width=145, height=25)
        self.campoNumero = tki.Entry(self)
        self.campoNumero.place(x=160, y=95, width=210, height=25)

        addBtn = tki.Button(self, text="Guardar contacto", command=self.agregar, font=negrita)
        addBtn.place(x=140, y=140, width=135, height=27)

        exitBtn = tki.Button(self, text="Salir", font = negrita, command=self.destroy)
        exitBtn.place(x=295, y=140, width=90, height=27)

        #redimensionar img
        self.iconImg = tki.PhotoImage(file="aggAmigo.png").subsample(7, 7) 
        contactosaggImg = tki.Label(self, image=self.iconImg) 
        contactosaggImg.place(x=430, y=20)


    def agregar(self):
        try:
            agregado = CreateContact.nuevoContacto(self.campoNombre.get(), self.campoNumero.get())
        except (OSError, ValueError) as error:
            messagebox.showerror("Error al agregar", str(error), parent=self)
            return

        if agregado:
            messagebox.showinfo("Agregar contacto", "El contacto fue agregado.", parent=self)
            self.campoNombre.delete(0, tki.END)
            self.campoNumero.delete(0, tki.END)
            self.campoNombre.focus_set()
        else:
            messagebox.showinfo("Agregar contacto", "Ya existe un contacto con ese nombre o número.", parent=self)
