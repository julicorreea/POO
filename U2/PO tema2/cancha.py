class cancha:
    __id__:str
    __tipop__:str
    __importe__:float
    def __init__(self,id,tipop,importe):
        self.__id__=id
        self.__tipop__=tipop
        self.__importe__=importe
    def getid(self):
        return self.__id__
    def gettipop(self):
        return self.__tipop__
    def getimporte(self):
        return self.__importe__
    def __str__(self):
        return f'id:{self.__id__}\n tipop:{self.__tipop__}\n importe:{self.__importe__}\n ___'