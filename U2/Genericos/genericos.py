import csv
import numpy as np
class x:
    __x__:
    __x__:
    __x__:
    __x__:
    __x__:
    def __init__(self,):
        self.__x__=x
        self.__x__=x
        self.__x__=x
        self.__x__=x
        self.__x__=x
    def get(self):
        return self.__x__
    def get(self):
        return self.__x__
    def get(self):
        return self.__x__
    def get(self):
        return self.__x__
    def get(self):
        return self.__x__
    def __str__(self):
        return f'x:{self.__x__}\n x:{self.__x__}\n x:{self.__x__}\n x:{self.__x__}\n x:{self.__x__}\n ___'
'''carga numpy'''
class gestorx:
    __lista__:np.ndarray
    __cantidad__:int
    __dimension__:int
    __incremento__:int
    def __init__(self):
        self.__cantidad__=0
        self.__dimension__=6
        self.__incremento__=1
        self.__lista__=np.empty(self.__dimension__,dtype=x)
    def carga(self):
        archivo=open(r"x",'r')
        reader=csv.reader(archivo, delimiter=";")
        band=True
        for fila in reader:
            if band:
                band=False
            else:
                if self.__cantidad__==self.__dimension__:
                    self.__dimension__+=self.__incremento__
                    self.__lista__.resize(self.__dimension__)
                self.__lista__[self.__cantidad__]=x(x(fila[0]), x(fila[1]), x(fila[2]))
                self.__cantidad__+=1
                
'''carga normal'''
class gestoralquiler:
    __lista__=list
    def __init__(self):
        self.__lista__=[]
    def carga(self):
        band=False
        archivo=open(r"x", 'r')
        reader = csv.reader(archivo, delimiter=';')
        for fila in reader:
            if not band:
                band=True
            else:
                x1 = x (x(fila[0]),x(fila[1]),x(fila[2]),x(fila[3]),x(fila[4]))
                self.__lista__.append(x1)
'''crear archivo'''     
def crearcsv(self):
        archivo= open("Lucas.csv", "w", newline="")
        writer = csv.writer(archivo, delimiter=",")
        writer.writerow(["DNI","Apellido","Nombre","Telefono","CVU","Saldo","Porcentaje"])
        for cuenta in self.__arregloCuentas:
            writer.writerow([cuenta.getDni(),cuenta.getApellido(),cuenta.getNombre(),cuenta.getTelefono(),cuenta.getCvu(),cuenta.getSaldo(),cuenta.getPorcentaje()])
        print("El archivo Cuentas.csv ha sido creado.")
        
if __name__ == '__main__':
    band=True
    gestor1 = gestorx()
    gestor2 = gestorx()
    gestor1.carga()
    gestor2.carga()
    gestorx.ordenar()
    while band==True:
        print('Opcion 1:\n')
        print('Opcion 2:\n')
        print('Opcion x Salir:\n')
        opcion = input('Ingrese una opcion\n')
        
        if opcion =='1':
        if opcion =='2':
        if opcion == 'x':
            band=False