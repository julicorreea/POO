import abc
from abc import ABC
class Vehiculo(ABC):
    __marca:str
    __modelo:str
    __año:int
    __cap:int
    __plazas:int
    __distancia:float
    __tarifa:float
    def __init__(self,marca,modelo,año,cap,plazas,distancia,tarifa):
        self.__marca=marca
        self.__modelo=modelo
        self.__año=año
        self.__cap=cap
        self.__plazas=plazas
        self.__distancia=distancia
        self.__tarifa=tarifa
    def getmarca(self):
        return self.__marca
    def getmodelo(self):
        return self.__modelo
    def getaño(self):
        return self.__año
    def getcap(self):
        return self.__cap
    def getplazas(self):
        return self.__plazas
    def getdistancia(self):
        return self.__distancia
    def gettarifa(self):
        return self.__tarifa
    
    @abc.abstractmethod
    def calcular(self):
        pass 

    def mostrar(self):
        print(f'MODELO: {self.__modelo}, AÑO DE FABRICACION: {self.__año}, CAPACIDAD DE PASAJEROS: {self.__cap}, TARIFA: {self.calcular()}')