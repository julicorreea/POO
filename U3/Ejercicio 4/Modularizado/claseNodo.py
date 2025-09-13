from clasePublicacion import *
class Nodo:
    __publicacion: Publicaciones
    __siguiente:object
    def __init__(self,p) -> None:
        self.__publicacion=p
        self.__siguiente=None
    def setsiguiente (self, siguiente):
        self.__siguiente=siguiente
    def getsiguiente(self):
        return self.__siguiente
    def getdato(self):
        return self.__publicacion