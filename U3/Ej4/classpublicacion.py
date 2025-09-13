from abc import ABC
class publicacion(ABC):
    __titulo:str
    __categ:str
    __precio:float
    def __init__(self,titulo,categ,precio) -> None:
        self.__titulo=titulo
        self.__categ=categ
        self.__precio=precio
    def gettitulo(self):
        return self.__titulo
    def getcateg(self):
        return self.__categ
    def getprecio(self):
        return self.__precio
    def mostrar (self): ##se tiene que llamar en todos igual
        print(f'TITULO: {self.__titulo}, CATEGORIA: {self.__categ}, PRECIO: {self.__precio}')
        