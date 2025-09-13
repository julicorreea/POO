from clasePublicacion import *
class Cd(Publicaciones):
    __tiempo:int
    __narrador:str
    def __init__(self, titulo, catego, precio, tiempo, narrador):
        super().__init__(titulo, catego, precio)
        self.__tiempo = tiempo
        self.__narrador = narrador
    def gettiempo(self):
        return self.__tiempo
    def getnarrador(self):
        return self.__narrador
    def __str__(self):
        return super().__str__() + f', TIEMPO: {self.__tiempo}, NARRADOR: {self.__narrador}'
    def mostrar(self):
        super().mostrar()
        print(f"Tiempo: {self.__tiempo}min , Narrador: {self.__narrador}")