class Cabaña:
    __numero:int
    __cantHab:int
    __cantCamasGrandes:int
    __cantCamasChicas:int
    __importeDia:float
    
    def __init__(self, num, cant, camasg, camasc, imp) -> None:
        self.__numero=num
        self.__cantHab=cant
        self.__cantCamasGrandes=camasg
        self.__cantCamasChicas=camasc
        self.__importeDia=imp

    def __str__(self) -> str:
        return f"{self.__numero}"

    def getNum(self):
        return self.__numero

    def getImp(self):
        return self.__importeDia

    def __ge__(self, other):
        cap=self.__cantCamasGrandes*2+self.__cantCamasChicas
        return cap>=other