from cancha import Cancha
import csv
import numpy as np

class GestorCanchas:
    __listacanchas:np.ndarray
    __cantidad: int
    __dimension: int
    __incremento: int
    def __init__(self) -> None:
        self.__cantidad=0
        self.__dimension=6
        self.__incremento=1
        self.__listacanchas=np.empty(self.__dimension, dtype=Cancha)
    
    def agregarCancha (self,unacancha):
        if self.__cantidad==self.__dimension:
            self.__dimension+=self.__incremento
            self.__listacanchas.rezise(self.__dimension)
        self.__listacanchas[self.__cantidad]=unacancha
        self.__cantidad+=1
    
    def cargar(self):
        bandera=False
        archivo=open("Canchas.csv",'r')
        reader=csv.reader(archivo,delimiter=';')
        for fila in reader:
            if bandera is False:
                bandera=True
            else:
                self.agregarCancha(Cancha(str(fila[0]),str(fila[1]),float(fila[2])))
        archivo.close()
        
    def mostrar(self):
        for cancha in self.__listacanchas:
            print(cancha)