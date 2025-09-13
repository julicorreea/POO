from claseVehiculo import Vehiculo
class Van(Vehiculo):
    __tipocarroceria:str
    def __init__(self,marca,mod,año,capa, numpla, dist, tarifa, tipocarroceria):
        super().__init__(marca, mod,año,capa, numpla,dist,tarifa)
        self.__tipocarroceria=tipocarroceria
    def gettipocarro(self):
        return self.__tipocarroceria

    def calcular(self):
        if self.__tipocarroceria == "minivan":
            return super().gettarifa() * 0.90
        else:
            return super().gettarifa() * 1.025