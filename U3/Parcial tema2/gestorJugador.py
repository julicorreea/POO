from Jugador import Jugador
import json
from datetime import datetime

class gestorJugador:
    __lista: list
    def __init__ (self):
        self.__lista = []
    
    def insertar(self, jugador, dificultad, puntaje):
        archivo = open("pysimonpuntajes.json", "r+")
        try:
            data = json.load(archivo)
        except json.JSONDecodeError:
            data = []
        
        fecha = datetime.now().strftime('%d/%m/%y')
        hora = datetime.now().strftime('%H:%M:%S')
        
        player = Jugador(jugador, fecha, hora, dificultad, puntaje)
        self.__lista.append(player)
        data.append(player.to_dict())
        
        archivo.seek(0)
        json.dump(data, archivo, indent=4)
        archivo.truncate()
        archivo.close()
    
    def leer(self):
        archivo = open("pysimonpuntajes.json", "r")
        try:
            data = json.load(archivo)
            self.__lista = []
            for item in data:
                jugador = Jugador(item["nombre"], item["fecha"], item["hora"], item["dificultad"], item["puntaje"])
                self.__lista.append(jugador)

        except json.JSONDecodeError:
            print("No hay datos en el archivo")
        finally:
            archivo.close()
        self.__lista.sort(reverse=True)
    
    def mostrar(self):
        for jugador in self.__lista:
            jugador.mostrar()
    
    def getLista(self):
        self.leer()
        return self.__lista