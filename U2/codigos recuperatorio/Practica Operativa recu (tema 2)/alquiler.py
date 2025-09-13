class Alquiler:
    __nombre:str
    __idCancha:int
    __fechain:str
    __horas:int
    __minutos:int
    __duracion:int
    def __init__(self,nombre,idcancha,horas,minutos,duracion):
        self.__nombre=nombre
        self.__idCancha=idcancha
        self.__horas=horas
        self.__minutos=minutos
        self.__duracion=duracion
        
    def getNombre(self):
        return self.__nombre
    def getidcancha(self):
        return self.__idCancha
    def gethoras(self):
        return self.__horas
    def getminutos(self):
        return self.__minutos
    def getduracion(self):
        return self.__duracion
    def __str__(self) -> str:
        return f'Nombre de reserva: {self.__nombre}, Id de cancha: {self.__idCancha}, Horas: {self.__horas}, Minutos: {self.__minutos}, Duracion: {self.__duracion}'
    def __gt__(self, other):
        if self.gethoras() == other.gethoras():
            return self.getminutos() > other.getminutos()
        return self.gethoras() > other.gethoras()