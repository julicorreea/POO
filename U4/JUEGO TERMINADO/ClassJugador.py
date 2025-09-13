class Jugador:
    #declaramos las variables que necesitamos
    def __init__(self, nombre, puntaje, fecha_hora, nivel):
        self.__nombre = nombre
        self.__puntaje = puntaje
        self.__fecha_hora = fecha_hora
        self.__nivel = nivel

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