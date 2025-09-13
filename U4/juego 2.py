import tkinter as tk
from tkinter import font, Menu
import random
import json
import datetime

class Jugador:
    def __init__(self, nombre, puntaje, fecha_hora, nivel) -> None:
        self.__nombre = nombre
        self.__puntaje = puntaje
        self.__fecha_hora = fecha_hora
        self.__nivel = nivel  # Agregar nivel como un atributo

    def getnombre(self):
        return self.__nombre

    def getpuntaje(self):
        return self.__puntaje
    
    def getfecha_hora(self):
        return self.__fecha_hora

    def getnivel(self):
        return self.__nivel

    def toJSON(self):
        return dict(__class__=self.__class__.__name__, __atributos__=dict(nombre=self.__nombre, puntaje=self.__puntaje, fecha_hora=self.__fecha_hora, nivel=self.__nivel))

    def __gt__(self, otro):
        return self.__puntaje > otro.__puntaje

class gestorJugador:
    def __init__(self):
        self.__jugadores = []

    def getlista(self):
        return self.__jugadores

    def agregar_jugador(self, nombre, puntaje, fecha_hora, nivel):  # Agregar nivel como un parámetro
        jugador = Jugador(nombre, puntaje, fecha_hora, nivel)  # Pasar el nivel al crear un jugador
        self.__jugadores.append(jugador)

    def toJSON(self):
        self.__jugadores.sort(reverse=True)
        return dict(__class__=self.__class__.__name__, jugadores=[jugador.toJSON() for jugador in self.__jugadores])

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
                for jugador in jugadores:
                    atributos = jugador['__atributos__']
                    nombre = atributos['nombre']
                    puntaje = atributos['puntaje']
                    fecha_hora = atributos['fecha_hora']
                    nivel=atributos['nivel']
                    jugadores_obj.agregar_jugador(nombre, puntaje, fecha_hora,nivel)
                return jugadores_obj

    def guardar_json_archivo(self, diccionario):
        print("Guardando archivo JSON...")
        try:
            with open(self.__path_archivo, 'w', encoding='UTF-8') as destino:
                json.dump(diccionario, destino, indent=4)
            print("Archivo JSON guardado correctamente")
        except Exception as e:
            print("Error al guardar archivo JSON:", e)

    def leer_json_archivo(self):
        try:
            with open(self.__path_archivo, encoding='UTF-8') as fuente:
                diccionario = json.load(fuente)
            return diccionario
        except FileNotFoundError:
            return dict(__class__='gestorJugador', jugadores=[])

    def default_encoder(self, obj):
        if isinstance(obj, datetime.datetime):
            return obj.strftime("%Y-%m-%d %H:%M:%S")
        else:
            return obj.toJSON()

class Respositorio:
    def __init__(self):
        self.__jugg = ObjectEncoder('pysimonpuntajes.json')
        diccionario = self.__jugg.leer_json_archivo()
        self.__manejador = self.__jugg.decodificar_diccionario(diccionario)

    def obtenerlista(self):
        return self.__manejador.getlista()
    
    def agregarjugador(self, nombre, puntaje, fecha_hora, nivel):
        self.__manejador.agregar_jugador(nombre, puntaje, fecha_hora, nivel)
        self.grabar_datos()
        
    def grabar_datos(self):
        self.__jugg.guardar_json_archivo(self.__manejador.toJSON())
        
class Aplicacion:
    ventana = 0
    posx_y = 0

    def __init__(self):
        self.__root = tk.Tk()
        self.__root.withdraw()
        self.ventana_secundaria()
        self.frame = tk.Frame(self.__root)
        self.timer = None

        self.__root.title("Ventana Principal")
        self.__root.geometry("450x380")
        self.sequence = []
        self.user_sequence = []
        self.score = 0
        self.high_score = 0
        self.__nombre_usuario = ""
        self.score_text = tk.StringVar()
        self.score_text.set("0")
        self.timer = None
        self.__nivel = 1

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
        self.canvas1.grid(row=2, column=0, sticky='nsew', pady=5, padx=5)
        self.canvas1.bind("<Button-1>", lambda event: self.click(0))

        self.canvas2 = tk.Canvas(self.frame, width=225, height=150, bg="red", highlightthickness=0)
        self.canvas2.grid(row=2, column=1, sticky='nsew', pady=5, padx=5)
        self.canvas2.bind("<Button-1>", lambda event: self.click(1))

        self.canvas3 = tk.Canvas(self.frame, width=225, height=150, bg="yellow", highlightthickness=0)
        self.canvas3.grid(row=3, column=0, sticky='nsew', pady=5, padx=5)
        self.canvas3.bind("<Button-1>", lambda event: self.click(2))

        self.canvas4 = tk.Canvas(self.frame, width=225, height=150, bg="blue", highlightthickness=0)
        self.canvas4.grid(row=3, column=1, sticky='nsew', pady=5, padx=5)
        self.canvas4.bind("<Button-1>", lambda event: self.click(3))

        self.play_button = tk.Button(self.frame, text="Jugar", command=self.play)
        self.play_button.grid(row=4, column=0, columnspan=4, pady=5, padx=5)

        self.score_label = tk.Label(self.frame, textvariable=self.score_text)
        self.score_label.grid(row=0, column=0, columnspan=2, sticky='nsew')
        
        self.__label_tiempo = tk.Label(self.frame, text="Tiempo: 5", font=('Arial', 12))
        self.__label_tiempo.grid(row=1, column=1, columnspan=2, pady=5, padx=5)

        self.frame.grid_rowconfigure(4, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)

        self.configurar_menu_principal()
        self.configurar_menu_dialogo()

    def configurar_menu_principal(self):
        barraMenu = Menu(self.__root)

        menuArchivo = Menu(barraMenu, tearoff=0)
        menuArchivo.add_command(label="Principiante", command=lambda: self.seleccionar_nivel(1))
        menuArchivo.add_command(label="Experto", command=lambda: self.seleccionar_nivel(2))
        menuArchivo.add_command(label="Super Experto", command=lambda: self.seleccionar_nivel(3))
        
        barraMenu.add_cascade(label="Seleccione Nivel", menu=menuArchivo)

        self.__root.config(menu=barraMenu)

    def seleccionar_nivel(self, nivel):
        self.__nivel = nivel
        if nivel == 1:  
            pass
        elif nivel == 2:
            self.__nivel=2
        elif nivel == 3:
            self.__nivel=3
        
            
    def configurar_menu_dialogo(self):
        barraMenu = Menu(self.__dialogo)

        menuArchivo = Menu(barraMenu, tearoff=0)
        menuArchivo.add_command(label="Ver Puntajes", command=self.verpuntajes)
        menuArchivo.add_command(label="Salir", command=self.salir)

        barraMenu.add_cascade(label="Archivo", menu=menuArchivo)

        self.__dialogo.config(menu=barraMenu)

    def ventana_secundaria(self):
        self.__dialogo = tk.Toplevel(self.__root)
        Aplicacion.ventana += 1
        Aplicacion.posx_y += 50
        tamypos = '350x100+' + str(Aplicacion.posx_y) + '+' + str(Aplicacion.posx_y)
        self.__dialogo.geometry(tamypos)
        self.__dialogo.resizable(0, 0)
        ident = self.__dialogo.winfo_id()
        titulo = str(Aplicacion.ventana) + ": " + str(ident)
        self.__dialogo.title(titulo)

        fuente = font.Font(weight='bold')
        self.datosLb = tk.Label(self.__dialogo, text='Datos del Jugador:', font=fuente)
        self.datosLb.grid(column=0, row=0, padx=5, pady=5, sticky='nsew')
        
        self.usuarioLbl = tk.Label(self.__dialogo, text="Jugador:", font=fuente)
        self.usuarioLbl.grid(column=0, row=1, padx=5, pady=5, sticky='nsew')
        
        self.__usuario = tk.StringVar()
        self.ctext1 = tk.Entry(self.__dialogo, textvariable=self.__usuario, width=30)
        self.ctext1.grid(column=1, row=1, padx=5, pady=5, sticky='nsew')
        
        self.boton1 = tk.Button(self.__dialogo, text="Iniciar Juego", command=self.cerrar_ventana_secundaria)
        self.boton1.grid(column=0, row=2, columnspan=2, padx=5, pady=5, sticky='nsew')

        self.__dialogo.grid_rowconfigure(0, weight=1)
        self.__dialogo.grid_rowconfigure(1, weight=1)
        self.__dialogo.grid_rowconfigure(2, weight=1)
        self.__dialogo.grid_columnconfigure(0, weight=1)
        self.__dialogo.grid_columnconfigure(1, weight=1)

    def cerrar_ventana_secundaria(self):
        self.__nombre_usuario = self.__usuario.get()
        self.__dialogo.destroy()
        self.__root.deiconify()
        self.score_text.set(f"{self.__nombre_usuario}: 0")

    def verpuntajes(self):
        __acerca = tk.Toplevel()
        __acerca.geometry("400x300")
        __acerca.resizable(width=False, height=False)
        __acerca.title("Puntajes")

        try:
            repo = Respositorio()
            jugadores = repo.obtenerlista()
        except FileNotFoundError:
            jugadores = []

        titles_frame = tk.LabelFrame(__acerca,text='Galeria de puntajes',font='arial',borderwidth=2)
        titles_frame.pack()
        titles_label = tk.Label(titles_frame, text="Nombre        Fecha y Hora              Puntaje")
        titles_label.pack()

        listbox = tk.Listbox(titles_frame, width=40)
        listbox.pack(anchor="w")

        for jugador in jugadores:
            listbox.insert(tk.END, f"{jugador.getnombre():<15} {jugador.getfecha_hora():<25} {jugador.getpuntaje()}")

        button_frame = tk.Frame(titles_frame)
        button_frame.pack()

        boton_salir = tk.Button(button_frame, text="Salir", command=__acerca.destroy)
        boton_salir.pack(pady=10)
        boton_salir.focus_set()

        __acerca.grab_set()
        self.__root.wait_window(__acerca)

    def salir(self):
        self.__root.quit()

    def play(self):
        self.sequence = []
        self.user_sequence = []
        self.score = 0
        self.score_text.set(f"{self.__nombre_usuario}: 0")
        if self.__nivel == 2 or self.__nivel == 1 :
            self.sequence.append(random.randint(0, 3))
        self.secuencia()

    def iniciar_temporizador(self):
        self.tiempo_restante = 5
        self.actualizar_temporizador()

    def actualizar_temporizador(self):
        self.__label_tiempo.config(text=f"Tiempo: {self.tiempo_restante}")
        if self.tiempo_restante > 0:
            self.timer = self.__root.after(500, self.actualizar_temporizador)
            self.tiempo_restante -= 1
        else:
            self.game_over()
            
    def secuencia(self):
        self.detener_temporizador()
        self.flash_index = 0
        self.canvas1.config(state='disabled')
        self.canvas2.config(state='disabled')
        self.canvas3.config(state='disabled')
        self.canvas4.config(state='disabled')
        if self.__nivel == 3:
            for _ in range(2):
                self.sequence.append(random.randint(0, 3))
                
        self.mostrar_secuencia()
        
    def mostrar_secuencia(self):
        if self.flash_index < len(self.sequence):
            i = self.sequence[self.flash_index]

            self.canvas1.config(bg="green")
            self.canvas2.config(bg="red")
            self.canvas3.config(bg="yellow")
            self.canvas4.config(bg="blue")

            if i == 0:
                self.canvas1.config(bg="white")
            elif i == 1:
                self.canvas2.config(bg="white")
            elif i == 2:
                self.canvas3.config(bg="white")
            elif i == 3:
                self.canvas4.config(bg="white")

            # Definir el tiempo de espera entre el cambio de colores
            tiempo_espera = 500  # milisegundos

            # Ajustar el tiempo de espera para los niveles 2 y 3
            if self.__nivel in (2, 3):
                tiempo_espera = 200  # tiempo más corto para niveles 2 y 3

            self.__root.after(tiempo_espera, lambda: self.reset(i))
            self.__root.after(tiempo_espera * 2, self.siguiente_flash)

        else:
            self.canvas1.config(state='normal')
            self.canvas2.config(state='normal')
            self.canvas3.config(state='normal')
            self.canvas4.config(state='normal')

            if self.__nivel in (2, 3):
                self.iniciar_temporizador()

    def siguiente_flash(self):
        self.flash_index += 1
        self.mostrar_secuencia()

    def volver_a_empezar(self):
        self.secuencia()

    def cambio_de_color(self):
        if self.flash_index < len(self.sequence):
            i = self.sequence[self.flash_index]

            self.canvas1.config(bg="green")
            self.canvas2.config(bg="red")
            self.canvas3.config(bg="yellow")
            self.canvas4.config(bg="blue")

            if i == 0:
                self.canvas1.config(bg="white")
                if self.flash_index + 1 < len(self.sequence):
                    i2 = self.sequence[self.flash_index + 1]
                    if i2 == 1:
                        self.canvas2.config(bg="white")
                    elif i2 == 2:
                        self.canvas3.config(bg="white")
                    elif i2 == 3:
                        self.canvas4.config(bg="white")
            elif i == 1:
                self.canvas2.config(bg="white")
                if self.flash_index + 1 < len(self.sequence):
                    i2 = self.sequence[self.flash_index + 1]
                    if i2 == 0:
                        self.canvas1.config(bg="white")
                    elif i2 == 2:
                        self.canvas3.config(bg="white")
                    elif i2 == 3:
                        self.canvas4.config(bg="white")
            elif i == 2:
                self.canvas3.config(bg="white")
                if self.flash_index + 1 < len(self.sequence):
                    i2 = self.sequence[self.flash_index + 1]
                    if i2 == 0:
                        self.canvas1.config(bg="white")
                    elif i2 == 1:
                        self.canvas2.config(bg="white")
                    elif i2 == 3:
                        self.canvas4.config(bg="white")
            elif i == 3:
                self.canvas4.config(bg="white")
                if self.flash_index + 1 < len(self.sequence):
                    i2 = self.sequence[self.flash_index + 1]
                    if i2 == 0:
                        self.canvas1.config(bg="white")
                    elif i2 == 1:
                        self.canvas2.config(bg="white")
                    elif i2 == 2:
                        self.canvas3.config(bg="white")

            self.__root.update()

            self.__root.after(500, lambda i=i: self.reset(i))
            self.__root.after(1000, self.cambio_de_color)

            self.flash_index += 2
        else:
            self.canvas1.config(state='normal')
            self.canvas2.config(state='normal')
            self.canvas3.config(state='normal')
            self.canvas4.config(state='normal')
            
    def detener_temporizador(self):
        if self.timer is not None:
            self.__root.after_cancel(self.timer)
            self.timer = None

    def reanudar_temporizador(self):
        if self.timer is None:
            self.actualizar_temporizador()
            
    def reset(self, i):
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

            if self.__nivel in (2, 3):  # Detener y reiniciar el temporizador solo para niveles 2 y 3
                if self.timer is not None:  # Verificar si el temporizador está activo antes de cancelarlo
                    self.__root.after_cancel(self.timer)
                self.iniciar_temporizador()

            if self.user_sequence[-1] != self.sequence[len(self.user_sequence) - 1]:
                self.game_over()
            elif len(self.user_sequence) == len(self.sequence):
                if self.user_sequence == self.sequence:
                    self.score += 1
                    self.score_text.set(f"{self.__nombre_usuario}: {self.score}")
                    self.sequence.append(random.randint(0, 3))
                    self.user_sequence = []
                    self.__root.after(2000, self.volver_a_empezar)
                else:
                    self.game_over()

    def button_clicked(self):
        self.__root.after_cancel(self.timer)
        self.timer = self.__root.after(self.timer_general, self.game_over)
        self.__root.after_cancel(self.color_change_timer)
        self.color_change_timer = self.__root.after(self.timer_color_change, self.cambio_de_color)
    
    def game_over(self):
        if self.timer is not None and self.__nivel in (2, 3):  
            self.__root.after_cancel(self.timer)
        self.play_button.config(state=tk.NORMAL)
        self.game_over_label = tk.Label(self.frame, text="GAME OVER!", font=("Arial", 10), fg="red")
        self.game_over_label.grid(row=1, column=0, columnspan=2, pady=5, padx=5)
        self.guardar_datos()

    def guardar_datos(self):
        try:
            nombre = self.__nombre_usuario
            puntaje = self.score
            fecha_hora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            nivel = self.__nivel  # Obtener el nivel actual del juego
            print("Nivel:", nivel)  # Agregar esta línea para imprimir el nivel
            repo = Respositorio()
            repo.agregarjugador(nombre, puntaje, fecha_hora, nivel)  # Pasar el nivel como un argumento adicional
            repo.grabar_datos()
        except Exception as e:
            print(f"Exception: {e}")

    def start_root(self):
        self.__root.mainloop()


if __name__ == "__main__":
    app = Aplicacion()
    app.start_root()