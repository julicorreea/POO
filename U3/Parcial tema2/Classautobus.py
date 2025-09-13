from Classvehiculo import Vehiculo
class Autobus(Vehiculo):
    __servicio:str
    __turno:str
    def __init__(self, marca, modelo, año, cap, plazas, distancia, tarifa,servicio,turno):
        super().__init__(marca, modelo, año, cap, plazas, distancia, tarifa)
        self.__servicio=servicio
        self.__turno=turno
    def getservicio(self):
        return self.__servicio
    def getturno(self):
        return self.__turno
    def calcular(self):
        if self.__turno=='nocturno' and self.__servicio == 'turismo':
            return float(super().gettarifa())*1.20
        else:
            return float(super().gettarifa())*1.05
