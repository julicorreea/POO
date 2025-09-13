from Classvehiculo import Vehiculo
class Van(Vehiculo):
    __carroceria:str
    def __init__(self, marca, modelo, año, cap, plazas, distancia, tarifa,carroceria):
        super().__init__(marca, modelo, año, cap, plazas, distancia, tarifa)
        self.__carroceria=carroceria
    def getcarroceria(self):
        return self.__carroceria
    def calcular(self):
        if self.__carroceria== 'minivan':
            return float(super().gettarifa())*0.9
        else:
            return float(super().gettarifa())*1.025
