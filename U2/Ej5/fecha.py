class fecha:
    __fecha__:str
    __idlocal__:int
    __idvis__:int
    __goll__:int
    __golvis__:int
    def __init__(self,fecha,idlocal,idvis,goll,golvis):
        self.__fecha__=fecha
        self.__idlocal__=idlocal
        self.__idvis__=idvis
        self.__goll__=goll
        self.__golvis__=golvis
    def __str__(self):
        return f'fecha:{self.__fecha__}\n idlocal:{self.__idlocal__}\n idvis:{self.__idvis__}\n goll:{self.__goll__}\ngolvis:{self.__golvis__}\n___'
    def getfecha(self):
        return self.__fecha__
    def getidlocal(self):
        return self.__idlocal__
    def getidvis(self):
        return self.__idvis__
    def getgoll(self):
        return self.__goll__
    def getgolvis(self):
        return self.__golvis__