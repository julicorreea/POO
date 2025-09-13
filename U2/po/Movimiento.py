class movimiento:
    __numtar__:int
    __fecha__:str
    __descrip__:str
    __tipom__:str
    __importe__:float
    def __init__(self, numtar, fecha, descrip, tipom, importe):
        self.__numtar__ = numtar
        self.__fecha__ = fecha
        self.__descrip__ = descrip
        self.__tipom__ = tipom
        self.__importe__ = importe

    def __str__(self):
        return f'numtar:{self.__numtar__}\n fecha:{self.__fecha__}\n descrip:{self.__descrip__}\n tipom:{self.__tipom__}\nimporte:{self.__importe__}\n ___'
    def getnumtar(self):
        return self.__numtar__
    def getfecha(self):
        return self.__fecha__
    def getdescrip(self):
        return self.__descrip__
    def gettipom(self):
        return self.__tipom__
    def getimporte(self):
        return self.__importe__
    def __lt__(self, other):
        return self.__numtar__ < other.__numtar__