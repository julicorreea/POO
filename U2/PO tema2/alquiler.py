class alquiler:
    __nom__:str
    __idcancha__:str
    __hora__:int
    __min__:int
    __durac__:int
    def __init__(self,nom,idcancha,hora,min,durac):
        self.__nom__=nom
        self.__idcancha__=idcancha
        self.__hora__=hora
        self.__min__=min
        self.__durac__=durac
    def getnom(self):
        return self.__nom__
    def getidcancha(self):
        return self.__idcancha__
    def gethora(self):
        return self.__hora__
    def getmin(self):
        return self.__min__
    def getdurac(self):
        return self.__durac__
    def __str__(self):
        return f'nom:{self.__nom__}\n idcancha:{self.__idcancha__}\n hora:{self.__hora__}\n min:{self.__min__}\n durac:{self.__durac__}\n ___'
    def __gt__(self, other):
        if self.gethora()==other.gethora():
            return self.getmin() > other.getmin() 
        return self.gethora()>other.gethora()