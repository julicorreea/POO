import csv
from claseVehiculo import Vehiculo
from claseVan import Van
from claseAutobus import Autobus

class GestorVehiculos:
    __lista=[]
    def __init__(self):
        self.__lista = []
    def carga(self):
        band=False
        with open(r"vehiculos.csv", "r") as archivo:
            reader = csv.reader(archivo, delimiter=";")
            for fila in reader:
                if not band:
                    band=True
                else:
                    if fila[0]=="A":
                        mov=Autobus(str(fila[8]),str(fila[9]),str(fila[1]),str(fila[2]),int(fila[3]),int(fila[4]),int(fila[5]),float(fila[6]),float(fila[7]))
                        self.__lista.append(mov)
                    elif fila[0]=="V":
                        movi=Van(str(fila[1]),str(fila[2]),int(fila[3]),int(fila[4]),int(fila[5]),float(fila[6]),float(fila[7]),str(fila[8]))
                        self.__lista.append(movi)
    def agregar(self):
        tipo=str(input("Ingrese el tipo de vehiculo (A para Autobus, V para Van): "))
        if tipo=="A":
            print("/////INGRESE LOS SIGUIENTES DATOS EN ORDEN/////")
            marca=str(input("Marca: "))
            mod=str(input("Modelo: "))
            año=int(input("Año: "))
            capa=int(input("Capacidad Pasajeros: "))
            nroplaza=int(input("Numero de plazas: "))
            dist=float(input("Distancia recorrida: "))
            tarifabase=float(input("Tarifa base: "))
            tiposer=str(input("Tipo servicio(turismo - interurbano: )"))
            turno=str(input("Turno(manana - tarde - noche: )"))
            mov=Autobus(tiposer,turno,marca,mod,año,capa, nroplaza,dist,tarifabase)
            self.__lista.append(mov)
        if tipo=="V":
            print("/////INGRESE LOS SIGUIENTES DATOS EN ORDEN/////")
            marca=str(input("Marca: "))
            mod=str(input("Modelo: "))
            año=int(input("Año: "))
            capa=int(input("Capacidad carga: "))
            nroplaza=int(input("Numero de plazas: "))
            dist=float(input("Distancia recorrida: "))
            tipocarro=str(input("Tipo de Van (Van-Minivan): "))
            tarifabase=float(input("Tarifa base: "))
            movi=Van(marca,mod,año,capa,nroplaza,dist,tarifabase, tipocarro)
            self.__lista.append(movi)
    def buscar(self):
        i=0
        cont=0
        pos=int(input("Ingrese posicion de la lista: "))
        while i<len(self.__lista):
            if cont==pos:
                if isinstance(self.__lista[i], Autobus):
                    print(f"se encontró tipo de vehiculo AUTOBUS en la posicion {i} ")
                elif isinstance(self.__lista[i], Van):
                    print(f"se encontró tipo de vehiculo VAN en la posicion {i} ")
            cont+=1
            i+=1
    
    def cantidadvehiculos(self):
        bus = van = 0
        i = 0
        while i < len(self.__lista):
            a = self.__lista[i]
            if isinstance(a, Autobus):
                bus +=1
            else:
                van+=1
            i+=1
        print(f"Hay un total de {bus} Autobuses y {van} Van's")
        
    def listar(self):
        i=0
        while i<len(self.__lista):
            aux=self.__lista[i]
            aux.mostrarparatodos()
            i+=1
            
            
        

                    
        
        
            
            
            
            
            
            
            
            

                        
                    
    
    