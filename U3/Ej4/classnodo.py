from classpublicacion import publicacion
class nodo:
    __publi: publicacion ##cada objeto es una publicacion q a su vez puede ser un libro o cd
    __siguiente:object ##guarda la siguiente componente a guardar
    def __init__(self,p):
        self.__publi=p
        self.__siguiente=None
    def setsiguiente (self, siguiente): ##para el carga
        self.__siguiente=siguiente
    def getsiguiente(self): ##para el listar
        return self.__siguiente
    def getpubli(self):
        return self.__publi