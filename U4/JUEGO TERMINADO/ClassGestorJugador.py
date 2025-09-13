from ClassJugador import Jugador

class GestorJugador:
    def __init__(self):
        #declaramos una lista para almacenar los jugadores
        self.__jugadores = []

    def getlista(self):
        return self.__jugadores

    def agregar_jugador(self, nombre, puntaje, fecha_hora, nivel):
        jugador = Jugador(nombre, puntaje, fecha_hora, nivel)
        self.__jugadores.append(jugador)

    def toJSON(self):
        self.__jugadores.sort(reverse=True)
        return dict(__class__=self.__class__.__name__, jugadores=[jugador.toJSON() for jugador in self.__jugadores])
