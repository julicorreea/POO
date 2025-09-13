class Cancha:
    __identificador: int
    __tipopiso: int
    __importehora: int
    def __init__(self,id,tipoPiso,importeHora):
        self.__identificador=id
        self.__tipopiso=tipoPiso
        self.__importehora=importeHora
    def getId(self):
        return self.__identificador
    def getTipopiso(self):
        return self.__tipopiso
    def getImporte(self):
        return self.__importehora
    def __str__(self) -> str:
        return f'Identificador: {self.__identificador}, Tipo de piso: {self.__tipopiso}, Importe por Hora: {self.__importehora}'
    