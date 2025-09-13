from classpublicacion import publicacion
class cd(publicacion):
    __min:int
    __narr:str
    def __init__(self,titulo,categ,precio,min,narr) -> None:
        super().__init__(titulo,categ,precio)
        self.__min=min
        self.__narr=narr
    def getmin(self):
        return self.__min
    def getnarr(self):
        return self.__narr
    def mostrar(self):
        super().mostrar()
        print(f'TIEMPO: {self.__min} NARRADOR: {self.__narr}')