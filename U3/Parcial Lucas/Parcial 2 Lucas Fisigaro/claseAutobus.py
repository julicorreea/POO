from claseVehiculo import Vehiculo
class Autobus(Vehiculo):
    __tiposervicio: str
    __turno: str
    def __init__(self, tiposer, turno, marca,mod,año,cap,numpla,dist,tarifa):
        super().__init__(marca,mod,año,cap,numpla,dist,tarifa)
        self.__tiposervicio=tiposer
        self.__turno=turno
    def gettiposer(self):
        return self.__tiposervicio
    def getturno(self):
        return self.__turno
    def calcular(self):
        if self.__turno == "noche" and self.__tiposervicio == "turismo":
            return float(super().gettarifa()) * 1.20
        else:
            return float(super().gettarifa()) * 1.05