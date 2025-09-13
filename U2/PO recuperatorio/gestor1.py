import numpy as np
from miembro import miembro
import csv
class gestormiembro:
    __lista__:np.ndarray
    __cantidad__:int
    __dimension__:int
    __incremento__:int
    def __init__(self):
        self.__cantidad__=0
        self.__dimension__=17
        self.__incremento__=1
        self.__lista__=np.empty(self.__dimension__,dtype=miembro)
    def carga(self):
        archivo=open(r"U2\PO recuperatorio\Miembros.csv",'r')
        reader=csv.reader(archivo, delimiter=";")
        band=True
        for fila in reader:
            if band:
                band=False
            else:
                if self.__cantidad__==self.__dimension__:
                    self.__dimension__+=self.__incremento__
                    self.__lista__.resize(self.__dimension__)
                self.__lista__[self.__cantidad__]=miembro(int(fila[0]), str(fila[1]), str(fila[2]))
                self.__cantidad__+=1
    def buscar(self, gestor2):
        buscar = str(input("Ingrese el correo electronico: "))
        i=0
        encontrado=False
        while i < len (self.__lista__) and encontrado== False:
            mi=self.__lista__[i]
            if buscar == mi.getcorreo():
                encontrado=True
                gestor2.obt(mi.getid())
            i+=1

    def verificar(self,D):
        i=0
        while i<len(self.__lista__) and self.__lista__[i].getid() != D:
            i=+1
        if i<len(self.__lista__):
            return self.__lista__[i]