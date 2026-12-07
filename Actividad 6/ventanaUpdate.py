import tkinter as tki
from tkinter import messagebox
from tkinter import font
from Ucontact import UpdateContact


class VentanaUpdate(tki.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Actualizar contacto")
        self.geometry("620x200")
        self.inicio()

    def inicio(self):
        negrita = font.Font(family="Helvetica", size=10, weight="bold")
        self.cursiva = font.Font(family="Helvetica", size=10, slant="italic", weight = "bold")
         
        tituloUpd =  tki.Label(self,text = "Actualizar número de un contacto", anchor = "center", font = self.cursiva,borderwidth = "1", relief = "solid")
        tituloUpd.place(x = 110, y = 10 )
        nombreUpd = tki.Label(self, text="Nombre:", anchor="w")
        nombreUpd.place(x=30, y=55, width=115, height=25)
        self.campoNombre = tki.Entry(self)
        self.campoNombre.place(x=140, y=55, width=210, height=25)

        nNuevo = tki.Label(self, text="Número nuevo:", anchor="w")
        nNuevo.place(x=30, y=90, width=115, height=25)
        self.campoNumero = tki.Entry(self)
        self.campoNumero.place(x=140, y=90, width=210, height=25)

        Updb=tki.Button(self, text="Actualizar", command=self.actualizar, font=negrita)
        Updb.place(x=140, y=150, width=100, height=27)

        closeB=tki.Button(self, text="Cerrar", command=self.destroy, font = negrita)
        closeB.place(x=250, y=150, width=100, height=27)
        self.campoNombre.focus_set()

        self.iconImg = tki.PhotoImage(file="UpdContacto.png").subsample(7, 7) 
        contactosupdImg = tki.Label(self, image=self.iconImg) 
        contactosupdImg.place(x=430, y=20)


    def actualizar(self):
        try:
            encontrado = UpdateContact.actualizar(self.campoNombre.get(), self.campoNumero.get())
        except (OSError, ValueError) as error:
            messagebox.showerror("Error al actualizar", str(error), parent=self)
            return

        if encontrado:
            messagebox.showinfo("Actualizar contacto", "Se realizó la actualización.", parent=self)
            self.destroy()
        else:
            messagebox.showinfo("Actualizar contacto", "El contacto no existe.", parent=self)
        
