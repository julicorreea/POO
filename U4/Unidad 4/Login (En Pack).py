from tkinter import *
from tkinter import ttk, font

class Aplicacion():
    __ventana:object
    __clave:object
    __usuario:object

    def __init__(self):
        self.__ventana = Tk()
        self.__ventana.title("Login")
        self.__ventana.resizable(0, 0)
        fuente = font.Font(weight='bold')
        self.usuarioLbl = ttk.Label(self.__ventana, text='Usuario: ', font=fuente)
        self.contraseñaLbl = ttk.Label(self.__ventana, text='Contraseña: ', font=fuente)
        self.__usuario = StringVar()
        self.__clave = StringVar()
        self.ctext1 = ttk.Entry(self.__ventana, textvariable=self.__usuario, width=30)
        self.ctext2 = ttk.Entry(self.__ventana, textvariable=self.__clave, width=30, show = '*')
        self.separ1 = ttk.Separator(self.__ventana, orient=HORIZONTAL)
        self.boton1 = ttk.Button(self.__ventana, text='Aceptar', command=self.aceptar)
        self.boton2 = ttk.Button(self.__ventana, text='Salir', command=quit)
        self.usuarioLbl.pack(side = TOP, fill = BOTH, expand=True, padx=5, pady=5)
        self.ctext1.pack(side = TOP, fill = X, expand= True, padx = 5, pady = 5)
        self.contraseñaLbl.pack(side=TOP, fill=BOTH, expand=True, padx = 5, pady = 5)
        self.ctext2.pack(side=TOP, fill=X, expand= True, padx=5, pady=5)
        self.separ1.pack(side=TOP, fill=X, expand= True, padx=5, pady=5)
        self.boton1.pack(side=LEFT, fill=X, expand= True, padx=5, pady=5)
        self.boton2.pack(side=RIGHT, fill=X, expand= True, padx=5, pady=5)
        self.ctext1.focus_set()
        self.__ventana.mainloop()

    def aceptar(self):
        if self.__clave.get() == 'tkinter':
            print("Acceso Permitido")
            print("Usuario: ", self.ctext1.get())
            print("Contraseña: ", self.ctext2.get())
        else:
            print("Acceso Denegado")
            self.__clave.set("")
            self.ctext2.focus_set()

def testAPP():
    mi_app = Aplicacion()

if __name__ == '__main__':
    testAPP()