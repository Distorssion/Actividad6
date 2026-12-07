import tkinter as tki
from tkinter import messagebox, ttk

from tkinter import font
from Dcontact import DeleteContact
from Rcontact import ReadContact


class VentanaDelete(tki.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Eliminar contacto")
        self.geometry("620x200")
        self.inicio()
        self.cargarNombres()

    def inicio(self):

        negrita = font.Font(family="Helvetica", size=10, weight="bold")
        self.cursiva = font.Font(family="Helvetica", size=10, slant="italic", weight = "bold")
                 
        tituloDEL =  tki.Label(self,text = "Actualizar número de un contacto", anchor = "center", font = self.cursiva,borderwidth = "1", relief = "solid")
        tituloDEL.place(x = 110, y = 10 )
        delName=tki.Label(self, text="Nombre:", anchor="w")
        delName.place(x=67, y=70, width=115, height=25)
        self.campoNombre = ttk.Combobox(self, state="normal", height=8)
        self.campoNombre.place(x=140, y=70, width=210, height=25)
        deleteC = tki.Button(self, text="Eliminar", command=self.eliminar, font =  negrita)
        deleteC.place(x=140, y=137, width=100, height=27)
        closeC = tki.Button(self, text="Cerrar", command=self.destroy, font = negrita)
        closeC.place(x=250, y=137, width=100, height=27)
        self.iconImg = tki.PhotoImage(file="delContacto.png").subsample(7, 7) 
        contactosdelImg = tki.Label(self, image=self.iconImg) 
        contactosdelImg.place(x=430, y=20)
        
        self.campoNombre.focus_set()

    #desplegable añadido para seleccionar los contactos ya creados
    def cargarNombres(self):
        try:
            contactos = ReadContact.listar()
        except (OSError, ValueError) as error:
            messagebox.showerror("Error al consultar", str(error), parent=self)
            return

        self.campoNombre["values"] = [contacto.nombre for contacto in contactos]
        self.campoNombre.set("")

    def eliminar(self):
        nombre = self.campoNombre.get()
        if not nombre:
            messagebox.showinfo("Eliminar contacto", "Selecciona un contacto.", parent=self)
            return

        if not messagebox.askyesno("Confirmar", f"¿Eliminar a {nombre}?", parent=self):
            return

        try:
            eliminado = DeleteContact.eliminar(nombre)
        except (OSError, ValueError) as error:
            messagebox.showerror("Error al eliminar", str(error), parent=self)
            return

        if eliminado:
            messagebox.showinfo("Eliminar contacto", "El contacto fue eliminado.", parent=self)
            self.cargarNombres()  
            messagebox.showinfo("Eliminar contacto", "El contacto no existe.", parent=self)