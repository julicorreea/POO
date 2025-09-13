class cliente:
    __nom__:str
    __ap__:str
    __dni__:str
    __numt__:int
    __saldo__:str
    def __init__(self, nom, ap, dni, numt, saldo):
        self.__nom__ = nom
        self.__ap__ = ap
        self.__dni__ = dni
        self.__numt__ = numt
        self.__saldo__ = saldo

    def __str__(self):
        return f'nom:{self.__nom__}\n ap:{self.__ap__}\n dni:{self.__dni__}\n numt:{self.__numt__}\nsaldo:{self.__saldo__}\n ___'
    def getnom(self):
        return self.__nom__
    def getap(self):
        return self.__ap__
    def getdni(self):
        return self.__dni__
    def getnumt(self):
        return self.__numt__
    def getsaldo(self):
        return self.__saldo__
    