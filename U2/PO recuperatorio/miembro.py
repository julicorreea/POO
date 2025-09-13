class miembro:
    __id__:int
    __nya__:str
    __correo__:str
    def __init__(self,id,nya,correo):
        self.__id__=id
        self.__nya__=nya
        self.__correo__=correo
    def getid(self):
        return self.__id__
    def getnya(self):
        return self.__nya__
    def getcorreo(self):
        return self.__correo__
    def __str__(self):
        return f'id:{self.__id__}\n nya:{self.__nya__}\n correo:{self.__correo__}\n ___'