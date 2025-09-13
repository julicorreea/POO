import csv
import numpy as np
from claseCabaña import Cabaña
class gestorCabaña:
    __gestor:np.ndarray
    __dimension:int
    __cantidad:int
    __incremento:int

    def __init__(self) -> None:
        self.__cantidad=0
        self.__incremento=1
        self.__dimension=10
        self.__gestor=np.empty(self.__dimension, dtype=Cabaña)

    def carga(self):
        archivo=open("practicas\\recu practica2\\Cabañas.csv")
        reader=csv.reader(archivo, delimiter=";")
        band=True
        for fila in reader:
            if band:
                band=False
            else:
                if self.__cantidad==self.__dimension:
                    self.__dimension+=self.__incremento
                    self.__gestor.resize(self.__dimension)
                self.__gestor[self.__cantidad]=Cabaña(int(fila[0]), int(fila[1]), int(fila[2]), int(fila[3]), float(fila[4]))
                self.__cantidad+=1

    def Capacidad(self, gestorReserva):
        huespedes=int(input("Ingrese la cantidad de huespedes: "))
        for cab in self.__gestor:
            reservada=gestorReserva.checkReserva(cab.getNum())
            if cab>=huespedes and not reservada:
                print(f"{cab.getNum()}")

    def getImpt(self, num):
        k=True
        i=0
        while k:
            cab=self.__gestor[i]
            i+=1
            if cab.getNum()==num:
                k=False
                return cab.getImp()