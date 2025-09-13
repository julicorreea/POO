from classpublicacion import publicacion
class libro(publicacion):
    __noma:str
    __fech:str
    __cantp:int
    def __init__(self,titulo,categ,precio, noma, fech, cantp) -> None:
        super().__init__(titulo,categ,precio)
        self.__noma=noma
        self.__fech=fech
        self.__cantp=cantp
    def getnoma(self):
        return self.__noma
    def getfech(self):
        return self.__fech
    def getcantp(self):
        return self.__cantp
    def mostrar(self):
        super().mostrar()
        print(f'NOMBRE: {self.__noma}, FECHA: {self.__fech}, CANTIDAD PAGINAS: {self.__cantp}')