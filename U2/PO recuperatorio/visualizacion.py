class visualizacion:
    __idm__:int
    __idp__:str
    __fech__:str
    __hora__:str
    __min__:int
    def __init__(self,idm,idp,fech,hora,min):
        self.__idm__=idm
        self.__idp__=idp
        self.__fech__=fech
        self.__hora__=hora
        self.__min__=min
    def getidm(self):
        return self.__idm__
    def getidp(self):
        return self.__idp__
    def getfech(self):
        return self.__fech__
    def gethora(self):
        return self.__hora__
    def getmin(self):
        return self.__min__
    def __str__(self):
        return f'idm:{self.__idm__}\n idp:{self.__idp__}\n fech:{self.__fech__}\n hora:{self.__hora__}\n min:{self.__min__}\n ___'
    def __eq__(self, other):
        return self.getidm() == other.getidm() and self.getfech() == other.getfech() and self.gethora() == other.gethora()