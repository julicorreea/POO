from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import font
class Aplicacion():
    __ventana: object
    __usuario: object
    __datos: object
    def __init__(self):
        self.__ventana = Tk()
        self.__ventana.title("Acceso")
        fuente = font.Font(weight='bold')
        self.usuarioLbl = tk.Label(self.__ventana, text="Jugador:",font=fuente)
        self.datosLb = tk.Label(self.__ventana, text='Datos del Jugador:',font=fuente)
        self.__usuario = StringVar()
        self.__usuario.set('')
        self.ctext1 = tk.Entry(self.__ventana, textvariable = self.__usuario, width=30)
        self.separ1 = ttk.Separator(self.__ventana, orient=HORIZONTAL)
        self.boton1 = tk.Button(self.__ventana, text="Iniciar Juego",command=self.aceptar)
        self.datosLb.pack(side=TOP,fill=BOTH,expand=False,padx=5, pady=5)
        self.boton1.pack(side=BOTTOM, fill=BOTH, expand=False,padx=5, pady=5)
        self.separ1.pack(side=BOTTOM, fill=BOTH, expand=False,padx=5, pady=5)
        self.usuarioLbl.pack(side=LEFT, fill=BOTH, expand=False,padx=5, pady=5)
        self.ctext1.pack(side=LEFT, fill=X, expand=False,padx=5, pady=5)
        self.usuarioLbl.pack(side=LEFT, fill=BOTH, expand=False,padx=5, pady=5)
        self.__ventana.mainloop()
    def aceptar(self):
        if self.__clave.get() == 'tkinter':
            print("Acceso permitido")
            print("Usuario: ", self.ctext1.get())
            print("Contraseña:", self.ctext2.get())
        else:
            print("Acceso denegado")
            self.__clave.set("")
            self.ctext2.focus_set()
    def testAPP():
        return 0    
class Interfaz(tk.Tk):
    root = tk.Tk()

    # Crear los widgets Canvas
    canvas_a = tk.Canvas(root, width=100, height=100, bg='#264653')
    canvas_b = tk.Canvas(root, width=100, height=100, bg='#2a9d8f')
    canvas_c = tk.Canvas(root, width=100, height=100, bg='#e9c46a')
    canvas_e = tk.Canvas(root, width=100, height=100, bg='#f4a261')

    # Opciones de empaquetado
    opts = {'padx': 10, 'pady': 10}
    canvas_a.pack(side=tk.LEFT, **opts)
    canvas_b.pack(side=tk.LEFT, **opts)
    canvas_c.pack(side=tk.LEFT, **opts)
    canvas_e.pack(side=tk.LEFT, **opts)
    
    color_alternativo = {
        '#264653': '#FFFFFF',
        '#2a9d8f': '#FFFFFF',
        '#e9c46a': '#FFFFFF',
        '#f4a261': '#FFFFFF'
    }
    def on_canvas_click(self, event, canvas):
        current_color = canvas.cget('bg')
        new_color = self.color_alternativo.get(current_color, current_color)
        canvas.config(bg=new_color)
        self.canvas_a.bind("<Button-1>", lambda event: self.on_canvas_click(event, self.canvas_a))
        self.canvas_b.bind("<Button-1>", lambda event: self.on_canvas_click(event, self.canvas_b))
        self.canvas_c.bind("<Button-1>", lambda event: self.on_canvas_click(event, self.canvas_c))
        self.canvas_e.bind("<Button-1>", lambda event: self.on_canvas_click(event, self.canvas_e))

    root.mainloop()

if __name__ == '__main__':
    i=Interfaz()
    a=Aplicacion()
    i.mainloop()
    a.testAPP()
    