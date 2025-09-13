import csv
from Classvehiculo import Vehiculo 
from Classautobus import Autobus
from Classvan import Van
class GestorVehiculo():
    __lista:list
    def __init__(self,lista) -> None:
        self.__lista=[]
    def carga(self):
        band=False
        archivo=open(r"U3\Parcial tema2\vehiculos.csv", 'r')
        reader = csv.reader(archivo, delimiter=';')
        for fila in reader:
            if not band:
                band=True
            else:
                if fila[0]=='A':
                    vehi = Autobus (fila[1],fila[2],int(fila[3]),int(fila[4]),int(fila[5]),float(fila[6]),float(fila[7]),fila[8],fila[9])
                    self.__lista.append(vehi)
                elif fila[0]=='V':
                    vehi = Van (fila[1],fila[2],int(fila[3]),int(fila[4]),int(fila[5]),float(fila[6]),float(fila[7]),fila[8])
                    self.__lista.append(vehi)
    def agregar(self):
        marca=input("Ingrese la marca del vehiculo: ")
        modelo=input("Ingrese el modelo del vehiculo: ")
        año=int(input("Ingrese el año del vehiculo: "))
        cap=int(input("Ingrese la capacidad del vehiculo: "))
        plazas=int(input("Ingrese el numero de plazas del vehiculo: "))
        distancia=float(input("Ingrese la distancia recorrida del vehiculo: "))
        tarifa=float(input("Ingrese la tarifa del vehiculo: "))
        tipo=input('Ingrese el tipo de vehiculo (A para Autobus o V para Van)\n')
        if tipo.upper()=='A':
            servicio=input("Ingrese el servicio del Autobus: ")
            turno=input("Ingrese el turno del Autobus: ")
            vehi = Autobus (marca,modelo,año,cap,plazas,distancia,tarifa,servicio,turno)
            self.__lista.append(vehi)
            print('Vehiculo ingresado!!\n')
        elif tipo.upper()=='V':
            carroceria=input("Ingrese la carroceria del Van: ")
            vehi = Van (marca,modelo,año,cap,plazas,distancia,tarifa,carroceria)
            self.__lista.append(vehi)
            print('Vehiculo ingresado!!\n')
    def encontrar(self,pos):
        i=0
        while i<len(self.__lista):
            if i==pos-1:
                if isinstance(self.__lista[i],Autobus):
                    print(f'En la posicion {pos} hay un Autobus\n')
                elif isinstance(self.__lista[i],Van):
                    print(f'En la posicion {pos} hay un Van\n')
            i+=1
    def contador(self):
        cont1=0
        cont2=0
        i=0
        while i<len(self.__lista):
            if isinstance(self.__lista[i],Autobus):
                cont1+=1
            elif isinstance(self.__lista[i],Van):
                cont2+=1
            i+=1
        print(f'Hay {cont1} Autobuses y {cont2} Vans\n')
        
    def listar(self):
        i=0
        while i<len(self.__lista):
            aux=self.__lista[i]
            aux.mostrar()
            i+=1