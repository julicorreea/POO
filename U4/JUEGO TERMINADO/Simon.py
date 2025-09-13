import tkinter as tk
from tkinter import font, Menu
import random
import json
import datetime
from ClassRepositorio import Respositorio
        
class Aplicacion:
    __ventana = 0
    __posx_y = 0

    def __init__(self):
        # Configuración inicial de la ventana principal
        self.__root = tk.Tk()
        self.__root.withdraw() # Oculta la ventana principal hasta que se cierre la secundaria
        self.ventana_secundaria() # Abre la ventana secundaria para ingresar datos del jugador
        self.__frame = tk.Frame(self.__root)
        self.__timer = None
        # Configuración de la ventana principal
        self.__root.title("Ventana Principal")
        self.__root.geometry("450x380")
        self.__sequence = []
        self.__user_sequence = []
        self.__score = 0
        self.__nombre_usuario = ""
        self.__score_text = tk.StringVar()
        self.__score_text.set("0")
        self.__timer = None
        self.__nivel = 1

        self.__frame = tk.Frame(self.__root)
        self.__frame.grid(row=0, column=0, sticky='nsew')

        self.__root.grid_rowconfigure(0, weight=1)
        self.__root.grid_columnconfigure(0, weight=1)

        self.__frame.grid_rowconfigure(2, weight=1)
        self.__frame.grid_rowconfigure(3, weight=1)
        self.__frame.grid_columnconfigure(0, weight=1)
        self.__frame.grid_columnconfigure(1, weight=1)
        self.__frame.grid_propagate(False)
        # Configuración de los botones de colores (canvas)
        self.canvas1 = tk.Canvas(self.__frame, width=225, height=150, bg="green", highlightthickness=0)
        self.canvas1.grid(row=2, column=0, sticky='nsew', pady=5, padx=5)
        self.canvas1.bind("<Button-1>", lambda event: self.click(0))

        self.canvas2 = tk.Canvas(self.__frame, width=225, height=150, bg="red", highlightthickness=0)
        self.canvas2.grid(row=2, column=1, sticky='nsew', pady=5, padx=5)
        self.canvas2.bind("<Button-1>", lambda event: self.click(1))

        self.canvas3 = tk.Canvas(self.__frame, width=225, height=150, bg="yellow", highlightthickness=0)
        self.canvas3.grid(row=3, column=0, sticky='nsew', pady=5, padx=5)
        self.canvas3.bind("<Button-1>", lambda event: self.click(2))

        self.canvas4 = tk.Canvas(self.__frame, width=225, height=150, bg="blue", highlightthickness=0)
        self.canvas4.grid(row=3, column=1, sticky='nsew', pady=5, padx=5)
        self.canvas4.bind("<Button-1>", lambda event: self.click(3))
        # Botón de inicio de juego
        self.play_button = tk.Button(self.__frame, text="Jugar", command=self.play)
        self.play_button.grid(row=4, column=0, columnspan=4, pady=5, padx=5)
        # Muestra la puntuación
        self.__score_label = tk.Label(self.__frame, textvariable=self.__score_text)
        self.__score_label.grid(row=0, column=0, columnspan=2, sticky='nsew')
        # Muestra el temporizador
        self.__label_tiempo = tk.Label(self.__frame, text="Tiempo: 5", font=('Arial', 12))
        self.__label_tiempo.grid(row=1, column=1, columnspan=2, pady=5, padx=5)

        self.__frame.grid_rowconfigure(4, weight=1)
        self.__frame.grid_columnconfigure(0, weight=1)
        self.__frame.grid_columnconfigure(1, weight=1)
        # Configuración de menus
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
        # Configura la ventana secundaria para ingresar datos del jugador
        self.__dialogo = tk.Toplevel(self.__root)
        Aplicacion.__ventana += 1
        Aplicacion.__posx_y += 50
        tamypos = '350x100+' + str(Aplicacion.__posx_y) + '+' + str(Aplicacion.__posx_y)
        self.__dialogo.geometry(tamypos)
        self.__dialogo.resizable(0, 0)
        ident = self.__dialogo.winfo_id()
        titulo = str(Aplicacion.__ventana) + ": " + str(ident)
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
        self.__score_text.set(f"{self.__nombre_usuario}: 0")
        
    def verpuntajes(self):
            # Menu de jugadores
            __acerca = tk.Toplevel()
            __acerca.geometry("400x300")
            __acerca.resizable(width=False, height=False)
            __acerca.title("Puntajes")
            try:
                repo = Respositorio()
                jugadores = repo.obtenerlista()
            except FileNotFoundError:
                jugadores = []

            titles_frame = tk.LabelFrame(__acerca, text='Galería de puntajes', font='arial', borderwidth=2)
            titles_frame.pack()
            titles_label = tk.Label(titles_frame, text="Nombre        Fecha y Hora              Puntaje        Nivel")
            titles_label.pack()

            listbox = tk.Listbox(titles_frame, width=50)
            listbox.pack(anchor="w")

            for jugador in jugadores:
                listbox.insert(tk.END, f"{jugador.getnombre():<15}         {jugador.getfecha_hora():<25}      {jugador.getpuntaje():<10}         {jugador.getnivel()}")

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
        # Es llamado desde el boton jugar para iniciar el juego
        self.__sequence = []
        self.__user_sequence = []
        self.__score = 0
        self.__score_text.set(f"{self.__nombre_usuario}: 0")
        
        if self.__nivel == 2 or self.__nivel == 1 :
            self.__sequence.append(random.randint(0, 3))
        else:
            for _ in range(1):
                self.__sequence.append(random.randint(0, 3))
                self.__sequence.append(random.randint(0, 3))
    
        self.secuencia()

    def iniciar_temporizador(self):
        self.tiempo_restante = 5
        self.actualizar_temporizador()

    def actualizar_temporizador(self):
        self.__label_tiempo.config(text=f"Tiempo: {self.tiempo_restante}")
        if self.tiempo_restante > 0:
            self.__timer = self.__root.after(500, self.actualizar_temporizador)
            self.tiempo_restante -= 1
        else:
            self.game_over()
            
    def secuencia(self):
        #Desabilita los botones para que no puedan ser tocados mientras se muestra la secuencia
        self.detener_temporizador()
        self.flash_index = 0
        self.canvas1.config(state='disabled')
        self.canvas2.config(state='disabled')
        self.canvas3.config(state='disabled')
        self.canvas4.config(state='disabled')
        self.mostrar_secuencia()
        
    def mostrar_secuencia(self):
        # Comprueba si el índice actual está dentro del rango de la secuencia
        if self.flash_index < len(self.__sequence):
            i = self.__sequence[self.flash_index]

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

            tiempo_espera = 500
            if self.__nivel in (2, 3):
                tiempo_espera = 200

            self.__root.after(tiempo_espera, lambda: self.reset(i))
            self.__root.after(tiempo_espera * 2, self.siguiente_flash)

        else:
            #Hablita los botones una vez que termina la secuencia
            self.canvas1.config(state='normal')
            self.canvas2.config(state='normal')
            self.canvas3.config(state='normal')
            self.canvas4.config(state='normal')

            if self.__nivel in (2, 3):
                #empieza a contar el temporizador una vez que termino la secuencia
                self.iniciar_temporizador()

    def siguiente_flash(self):
        #aumenta el indice
        self.flash_index += 1
        self.mostrar_secuencia()

    def volver_a_empezar(self):
        self.secuencia()

    def cambio_de_color(self):
        # muestra dos colores a la vez alternando entre ellos.
        if self.flash_index < len(self.__sequence):
            i = self.__sequence[self.flash_index]

            self.canvas1.config(bg="green")
            self.canvas2.config(bg="red")
            self.canvas3.config(bg="yellow")
            self.canvas4.config(bg="blue")

            if i == 0:
                self.canvas1.config(bg="white")
                if self.flash_index + 1 < len(self.__sequence):
                    i2 = self.__sequence[self.flash_index + 1]
                    if i2 == 1:
                        self.canvas2.config(bg="white")
                    elif i2 == 2:
                        self.canvas3.config(bg="white")
                    elif i2 == 3:
                        self.canvas4.config(bg="white")
            elif i == 1:
                self.canvas2.config(bg="white")
                if self.flash_index + 1 < len(self.__sequence):
                    i2 = self.__sequence[self.flash_index + 1]
                    if i2 == 0:
                        self.canvas1.config(bg="white")
                    elif i2 == 2:
                        self.canvas3.config(bg="white")
                    elif i2 == 3:
                        self.canvas4.config(bg="white")
            elif i == 2:
                self.canvas3.config(bg="white")
                if self.flash_index + 1 < len(self.__sequence):
                    i2 = self.__sequence[self.flash_index + 1]
                    if i2 == 0:
                        self.canvas1.config(bg="white")
                    elif i2 == 1:
                        self.canvas2.config(bg="white")
                    elif i2 == 3:
                        self.canvas4.config(bg="white")
            elif i == 3:
                self.canvas4.config(bg="white")
                if self.flash_index + 1 < len(self.__sequence):
                    i2 = self.__sequence[self.flash_index + 1]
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
        if self.__timer is not None:
            self.__root.after_cancel(self.__timer)
            self.__timer = None

    def reanudar_temporizador(self):
        if self.__timer is None:
            self.actualizar_temporizador()
            
    def reset(self, i):
        #resetea los colores a sus originales
        if i == 0:
            self.canvas1.config(bg="green")
        elif i == 1:
            self.canvas2.config(bg="red")
        elif i == 2:
            self.canvas3.config(bg="yellow")
        elif i == 3:
            self.canvas4.config(bg="blue")

    def click(self, i):
        #registra el click del usuario
        if self.canvas1.cget('state') == 'normal' and self.canvas2.cget('state') == 'normal' and self.canvas3.cget('state') == 'normal' and self.canvas4.cget('state') == 'normal':
            self.__user_sequence.append(i)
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

            if self.__nivel in (2, 3):
                if self.__timer is not None:
                    self.__root.after_cancel(self.__timer)
                self.iniciar_temporizador()

            if self.__user_sequence[-1] != self.__sequence[len(self.__user_sequence) - 1]:
                self.game_over()
            elif len(self.__user_sequence) == len(self.__sequence):
                if self.__user_sequence == self.__sequence:
                    self.__score += 1
                    self.__score_text.set(f"{self.__nombre_usuario}: {self.__score}")
                    if self.__nivel == 2 or self.__nivel == 1 :
                        self.__sequence.append(random.randint(0, 3))
                    else:
                        for _ in range(1):
                            self.__sequence.append(random.randint(0, 3))
                            self.__sequence.append(random.randint(0, 3))
                    self.__user_sequence = []
                    self.__root.after(2000, self.volver_a_empezar)
                else:
                    self.game_over()
                    
    def game_over(self):
        if self.__timer is not None and self.__nivel in (2, 3):  
            self.__root.after_cancel(self.__timer)
        self.play_button.config(state=tk.NORMAL)
        self.game_over_label = tk.Label(self.__frame, text="GAME OVER!", font=("Arial", 10), fg="red")
        self.game_over_label.grid(row=1, column=0, columnspan=2, pady=5, padx=5)
        self.guardar_datos()

    def guardar_datos(self):
        #almacena en el .json
        try:
            nombre = self.__nombre_usuario
            puntaje = self.__score
            fecha_hora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            nivel = self.__nivel
            repo = Respositorio()
            repo.agregarjugador(nombre, puntaje, fecha_hora, nivel)
            repo.grabar_datos()
        except Exception as e:
            print(f"Exception: {e}")

    def start(self):
        self.__root.mainloop()

if __name__ == "__main__":
    app = Aplicacion()
    app.start()