class equipo:
    __id__:int
    __nom__:str
    __golf__:int
    __golesc__:int
    __dif__:int
    __puntos__:int
    def __init__(self,id,nom,golf,golsec,dif,puntos) -> None:
        self.__id__=id
        self.__nom__=nom
        self.__golf__=golf
        self.__golesc__=golsec
        self.__dif__=dif
        self.__puntos__=puntos
    def __str__(self):
        return f'id:{self.__id__}\n nom:{self.__nom__}\n golf:{self.__golf__}\n golesc:{self.__golesc__}\ndif:{self.__dif__}\npuntos:{self.__puntos__}\n ___'
    def getid(self):
        return self.__id__
    def getnom(self):
        return self.__nom__
    def getgolf(self):
        return self.__golf__
    def getgolesc(self):
        return self.__golesc__
    def getdif(self):
        return self.__dif__
    def getpuntos(self):
        return self.__puntos__
    def setgolf(self,goles):
        self.__golf__=+goles
    def setgolesc(self,goles):
        self.__golesc__=+goles
    def setdif(self,g,c):
        self.__dif__=g-c
    def setpuntos(self,puntos):
        self.__puntos__=puntos
    def __gt__(self, other):
        if self.getpuntos()==other.getpuntos():
            return self.getdif()> other.getdif()
        elif self.getdif()==other.getdif():
            return self.golf>other.golf()