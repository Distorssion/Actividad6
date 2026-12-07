import tkinter as tki
from tkinter import messagebox, ttk, font

from Rcontact import ReadContact


class VentanaRead(tki.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Consultar contactos")
        self.geometry("620x310")
        self.inicio()
        self.cargarContactos()

    def inicio(self):
        style = ttk.Style()
        cursiva = font.Font(family="Helvetica", size = 9, slant="italic", weight="bold")
        negrita = font.Font(family="Helvetica", size=10, weight="bold")
        style.configure("Treeview.Heading", font = negrita)

        self.tabla = ttk.Treeview(self, columns=("nombre", "numero"), show="headings")
        self.tabla.heading("nombre", text="Nombre", anchor="w")
        self.tabla.heading("numero", text="Número", anchor="w")
        self.tabla.column("nombre", width=240, anchor="w")
        self.tabla.column("numero", width=173, anchor="w")
        self.tabla.place(x=20, y=20, width=413, height=220)

        scroll = ttk.Scrollbar(self, orient="vertical", command=self.tabla.yview)
        scroll.place(x=433, y=20, width=17, height=220)
        self.tabla.configure(yscrollcommand=scroll.set)

        self.estado = tki.Label(self, anchor="w", font = negrita)
        self.estado.place(x=20, y=250, width=430, height=23)

        rContactos = tki.Button(self, text="Recargar contactos", command=self.cargarContactos, font =  cursiva)
        rContactos.place(x=210, y=270, width=127, height=27)
        closeW = tki.Button(self, text="Cerrar", command=self.destroy, font =  cursiva)
        closeW.place(x=350, y=270, width=100, height=27)

        lblLista =tki.Label(self, text = "Lista de contactos", anchor = "w", font = negrita)
        lblLista.place(x= 460, y=20)

        #redimensionar img
        self.iconImg = tki.PhotoImage(file="contactosIcono.png").subsample(7, 7) 
        contactosImg = tki.Label(self, image=self.iconImg) 
        contactosImg.place(x=450, y=60)

    def cargarContactos(self):
        try:
            contactos = ReadContact.listar()
        except (OSError, ValueError) as error:
            messagebox.showerror("Error al consultar", str(error), parent=self)
            return

        self.tabla.delete(*self.tabla.get_children())
        for contacto in contactos:
            self.tabla.insert("", tki.END, values=(contacto.nombre, contacto.numero))

        self.estado.configure(text=f"Contactos registrados: {len(contactos)}")
