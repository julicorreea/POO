class Reserva:
    __numeroReserva:int
    __nombre:str
    __numCabañaAsig:int
    __fecha:str
    __huesped:int
    __cantDias:int
    __importeSeña:float
    
    def __init__(self, num, nom, numCab, fecha, cant, dias, imp) -> None:
        self.__numeroReserva=num
        self.__nombre=nom
        self.__numCabañaAsig=numCab
        self.__fecha=fecha
        self.__huesped=cant
        self.__cantDias=dias
        self.__importeSeña=imp

    def getNum(self):
        return self.__numCabañaAsig

    def getFecha(self):
        return self.__fecha

    def getSeña(self):
        return self.__importeSeña
    
    def getDias(self):
        return self.__cantDias

    def mostrar(self, gestorCabaña, imp):
        print(f"{self.__numCabañaAsig}\t\t{gestorCabaña.getImpt(self.__numCabañaAsig)}\t{self.__cantDias}\t\t{self.__importeSeña}\t{imp}")
    
