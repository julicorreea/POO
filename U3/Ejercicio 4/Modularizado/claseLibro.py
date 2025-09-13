from clasePublicacion import *
class Libro(Publicaciones):
    __nombre:str
    __fecha:str
    __cantpag:int
    def __init__(self, titulo, catego, precio, nombre, fecha, cantp):
        super().__init__(titulo, catego, precio)
        self.__nombre = nombre
        self.__fecha = fecha
        self.__cantpag = cantp
    def getnom(self):
        return self.__nombre
    def getfecha(self):
        return self.__fecha
    def getcantp(self):
        return self.__cantpag
    def __str__(self):
        return super().__str__() + f', NOMBRE: {self.__nombre}, FECHA: {self.__fecha}, CANTIDAD PAGINAS: {self.__cantpag}'
    def mostrar(self):
        super().mostrar()
        print(f"Nombre: {self.__nombre}, Fecha: {self.__fecha}, Cantidad de paginas: {self.__cantpag}")
