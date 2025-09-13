import tkinter as tk
from tkinter import ttk
from tkinter import font
import json
import random

class Jugador:
    __nombre:str
    __puntaje:str
    
    def __init__(self, puntaje, nombre) -> None:
        self.__nombre=nombre
        self.__puntaje=puntaje
        
    def toJSON(self):
        d = dict(__class__=self.__class__.__name__,__atributos__=dict(
            nombre=self.__nombre,
            puntaje=self.__puntaje
        ))

class gestorJugador:
    __jugadores:list
    def __init__(self):
        self.__jugadores=[]
    
    def agregar_jugador(self, nombre, puntaje):
        jugador = {"nombre": nombre, "puntaje": puntaje}
        self.__jugadores.append(jugador)
    
    def toJSON(self):
        d = dict(__class__=self.__class__.__name__,jugadores=[Jugador.toJSON() for Jugador in self.__jugadores])
        return d

    """ def guardar_datos(self):
        datos = {"jugadores": self.jugadores}
        with open(self.archivo, "w") as f:
            json.dump(datos, f, indent=4)

    def cargar_datos(self, archivo):
        try:
            with open(archivo, "r") as f:
                datos = json.load(f)
                return datos["jugadores"]
        except FileNotFoundError:
            return []

    def get_jugadores(self):
        return self.jugadores

    def get_jugador_by_nombre(self, nombre):
        for jugador in self.jugadores:
            if jugador["nombre"] == nombre:
                return jugador
        return None

    def update_puntaje(self, nombre, puntaje):
        jugador = self.get_jugador_by_nombre(nombre)
        if jugador:
            jugador["puntaje"] = puntaje

    def __str__(self):
        return str(self.jugadores) """
    
class ObjectEncoder:
    def __init__(self, path_archivo):
        self.__path_archivo = path_archivo

    def decodificar_diccionario(self, d):
        if '__class__' not in d:
            return d
        else:
            class_name = d['__class__']
            class_ = eval(class_name)
            if class_name == 'gestorJugador':
                jugadores = d['jugadores']
                jugadores_obj = class_()
                for i in range(len(jugadores)):
                    d_jugador = jugadores[i]
                    class_name = d_jugador.pop('__class__')
                    class_ = eval(class_name)
                    atributos = d_jugador['__atributos__']
                    un_jugador = class_(**atributos)
                    jugadores_obj.agregar_jugador(un_jugador['nombre'], un_jugador['puntaje'])
                return jugadores_obj

    def guardar_json_archivo(self, diccionario):
        with open(self.__path_archivo, 'w', encoding='UTF-8') as destino:
            json.dump(diccionario, destino, indent=4)

    def leer_json_archivo(self):
        with open(self.__path_archivo, encoding='UTF-8') as fuente:
            diccionario = json.load(fuente)
        return diccionario
    
class Aplicacion:
    def __init__(self):
        self.__jugadores = gestorJugador() #?
        self.__dialogo = tk.Tk()
        self.__dialogo.title("Ventana de Diálogo")
        self.__dialogo.geometry("350x100")
        self.__dialogo.resizable(0,0)
        self.archivo='pysimonpuntajes.json'
        self.sequence = []
        self.user_sequence = []
        self.score = 0
        self.high_score = 0
        
        fuente = font.Font(weight='bold')
        self.datosLb = tk.Label(self.__dialogo, text='Datos del Jugador:', font=fuente)
        self.datosLb.grid(column=0, row=0, padx=5, pady=5, sticky='nsew')
        
        self.usuarioLbl = tk.Label(self.__dialogo, text="Jugador:", font=fuente)
        self.usuarioLbl.grid(column=0, row=1, padx=5, pady=5, sticky='nsew')
        
        self.__usuario = tk.StringVar()
        self.__usuario.set('')
        self.ctext1 = tk.Entry(self.__dialogo, textvariable=self.__usuario, width=30)
        self.ctext1.grid(column=1, row=1, padx=5, pady=5, sticky='nsew')
        
        self.boton1 = tk.Button(self.__dialogo, text="Iniciar Juego", command=self.abrir_ventana_principal)
        self.boton1.grid(column=0, row=2, columnspan=2, padx=5, pady=5, sticky='nsew')

        self.__dialogo.grid_rowconfigure(0, weight=1)
        self.__dialogo.grid_rowconfigure(1, weight=1)
        self.__dialogo.grid_rowconfigure(2, weight=1)
        self.__dialogo.grid_columnconfigure(0, weight=1)
        self.__dialogo.grid_columnconfigure(1, weight=1)

        self.__dialogo.mainloop()

    def abrir_ventana_principal(self):
        self.__root = tk.Toplevel(self.__dialogo)
        self.__root.title("Ventana Principal")
        self.__root.geometry("450x380")

        self.frame = tk.Frame(self.__root)
        self.frame.grid(row=0, column=0, sticky='nsew')

        self.__root.grid_rowconfigure(0, weight=1)
        self.__root.grid_columnconfigure(0, weight=1)
        
        self.frame.grid_rowconfigure(2, weight=1)
        self.frame.grid_rowconfigure(3, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)
        self.frame.grid_propagate(False)

        self.canvas1 = tk.Canvas(self.frame, width=225, height=150, bg="green", highlightthickness=0)
        self.canvas1.grid(row=2, column=0, sticky='nsew',pady=5,padx=5)
        self.canvas1.bind("<Button-1>", lambda event: self.click(0))

        self.canvas2 = tk.Canvas(self.frame, width=225, height=150, bg="red", highlightthickness=0)
        self.canvas2.grid(row=2, column=1, sticky='nsew',pady=5,padx=5)
        self.canvas2.bind("<Button-1>", lambda event: self.click(1))

        self.canvas3 = tk.Canvas(self.frame, width=225, height=150, bg="yellow", highlightthickness=0)
        self.canvas3.grid(row=3, column=0, sticky='nsew',pady=5,padx=5)
        self.canvas3.bind("<Button-1>", lambda event: self.click(2))

        self.canvas4 = tk.Canvas(self.frame, width=225, height=150, bg="blue", highlightthickness=0)
        self.canvas4.grid(row=3, column=1, sticky='nsew',pady=5,padx=5)
        self.canvas4.bind("<Button-1>", lambda event: self.click(3))

        self.play_button = tk.Button(self.frame, text="Jugar", command=self.play)
        self.play_button.grid(row=4, column=0, columnspan=4,pady=5,padx=5)

        texto_ingresado = self.__usuario.get()
        self.score_label = tk.Label(self.frame, text=texto_ingresado+": 0")
        self.score_label.grid(row=0, column=0, columnspan=2, sticky='nsew')

        self.high_score_label = tk.Label(self.frame, text="Mayor Puntaje: 0")
        self.high_score_label.grid(row=1, column=0, columnspan=2, sticky='nsew')
 
        self.frame.grid_rowconfigure(4, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)
     
    def play(self):
        self.sequence = []
        self.user_sequence = []
        self.score = 0
        nombre_ingresado = self.__usuario.get()
        self.score_label['text'] = f"{nombre_ingresado}:"
        for i in range(1):
            self.sequence.append(random.randint(0, 3))
        self.flash_sequence()
    
    def flash_sequence(self):
        self.flash_index = 0
        self.canvas1.config(state='disabled')
        self.canvas2.config(state='disabled')
        self.canvas3.config(state='disabled')
        self.canvas4.config(state='disabled')
        self.flash_timer()
    
    def start_again(self):
        self.flash_sequence()

    def flash_timer(self):
        if self.flash_index < len(self.sequence):
            i = self.sequence[self.flash_index]
            if i == 0:
                self.canvas1.config(bg="white")
            elif i == 1:
                self.canvas2.config(bg="white")
            elif i == 2:
                self.canvas3.config(bg="white")
            elif i == 3:
                self.canvas4.config(bg="white")
            self.__root.update()
            self.__root.after(500, lambda i=i: self.reset_canvas(i))
            self.__root.after(1000, self.flash_timer)
            self.flash_index += 1
        else:
            self.canvas1.config(state='normal')
            self.canvas2.config(state='normal')
            self.canvas3.config(state='normal')
            self.canvas4.config(state='normal')

    def reset_canvas(self, i):
        if i == 0:
            self.canvas1.config(bg="green")
        elif i == 1:
            self.canvas2.config(bg="red")
        elif i == 2:
            self.canvas3.config(bg="yellow")
        elif i == 3:
            self.canvas4.config(bg="blue")
            
    def click(self, i):
        if self.canvas1.cget('state') == 'normal' and self.canvas2.cget('state') == 'normal' and self.canvas3.cget('state') == 'normal' and self.canvas4.cget('state') == 'normal':
            self.user_sequence.append(i)
            if i == 0:
                self.canvas1.config(bg="white")
                self.__root.after(100, lambda: self.canvas1.config(bg="green"))
            elif i == 1:
                self.canvas2.config(bg="white")
                self.__root.after(100, lambda: self.canvas2.config(bg="red"))
            elif i == 2:
                self.canvas3.config(bg="white")
                self.__root.after(100, lambda: self.canvas3.config(bg="yellow"))
            elif i == 3:
                self.canvas4.config(bg="white")
                self.__root.after(100, lambda: self.canvas4.config(bg="blue"))
            if self.user_sequence[-1] != self.sequence[len(self.user_sequence) - 1]:
                self.game_over()
            elif len(self.user_sequence) == len(self.sequence):
                if self.user_sequence == self.sequence:
                    self.score += 1
                    nombre_ingresado = self.__usuario.get()
                    self.score_label['text'] = f'{nombre_ingresado}:'+ str(self.score)
                    self.sequence.append(random.randint(0, 3))
                    self.user_sequence = []
                    self.__root.after(2000, self.start_again)
                else:
                    self.game_over()
                    
    def game_over(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.high_score_label['text'] = f"Mayor Puntaje: {self.high_score}"
        self.score_label['text'] = f"GAME OVER!: {self.score}"
        puntaje = self.score
        self.__jugadores.agregar_jugador(self.__usuario.get(), puntaje)
        self.__jugadores.guardar_datos()

    def run(self):
        puntaje = self.score
        self.__jugadores.agregar_jugador(self.__usuario.get(),puntaje)
        self.__jugadores.guardar_datos('pysimonpuntajes.json')
        
    def start_root(self):
        self.__root.mainloop()

if __name__ == "__main__":
    app = Aplicacion()
    app.__dialogo.mainloop()
    app.run()