import abc
from abc import ABC
class Vehiculo(ABC):
    __marca: str
    __mod: str
    __añofab: int
    __cantpas: int
    __numplazas: int
    __distancia: float
    __tarifa: float
    def __init__(self,marca,mod,añofab,cantpas,numplazas,distancia,tarifa):
        self.__marca=marca
        self.__mod=mod
        self.__añofab=añofab
        self.__cantpas=cantpas
        self.__numplazas=numplazas
        self.__distancia=distancia
        self.__tarifa=tarifa
    def getmarca(self):
        return self.__marca
    def getmod(self):
        return self.__mod
    def getaño(self):
        return self.__añofab
    def getcantpas(self):
        return self.__cantpas
    def getnumplazas(self):
        return self.__numplazas
    def getdist(self):
        return self.__distancia
    def gettarifa(self):
        return self.__tarifa
    
    @abc.abstractmethod
    def calcular(self):
        pass
    def mostrarparatodos(self):
        print (f"Modelo: {self.__mod}, Año: {self.__añofab}, Capacidad: {self.__cantpas} Tarifa: {self.calcular()}")