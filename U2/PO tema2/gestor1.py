import numpy as np
from cancha import cancha
import csv
class gestorcancha:
    __lista__:np.ndarray
    __cantidad__:int
    __dimension__:int
    __incremento__:int
    def __init__(self):
        self.__cantidad__=0
        self.__dimension__=6
        self.__incremento__=1
        self.__lista__=np.empty(self.__dimension__,dtype=cancha)
    def carga(self):
        archivo=open(r"C:\Users\User\Desktop\Juli\Facu\POO\U2\PO tema2\Canchas.csv",'r')
        reader=csv.reader(archivo, delimiter=";")
        band=True
        for fila in reader:
            if band:
                band=False
            else:
                if self.__cantidad__==self.__dimension__:
                    self.__dimension__+=self.__incremento__
                    self.__lista__.resize(self.__dimension__)
                self.__lista__[self.__cantidad__]=cancha(str(fila[0]), str(fila[1]), float(fila[2]))
                self.__cantidad__+=1