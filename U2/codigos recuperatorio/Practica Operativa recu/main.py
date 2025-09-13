import csv
import numpy as np
class Cabaña:
    __numero: int
    __cantHab: int
    __canCamasXL: int
    __canCamasS:int
    __importe:float
    def __init__(self,numero,cantHabi,cantXL,cantChica,importe):
        self.__numero=numero
        self.__cantHab=cantHabi
        self.__canCamasXL=cantXL
        self.__canCamasS=cantChica
        self.__importe=importe
    def getNumero(self):
        return self.__numero
    def getHabita(self):
        return self.__cantHab
    def getCamasXL(self):
        return self.__canCamasXL
    def getCamaschicas(self):
        return self.__canCamasS
    def getImporte(self):
        return self.__importe
    def __ge__ (self,other):
        cap=self.__canCamasXL*2+self.__canCamasS
        return cap>=other
    def __str__(self) -> str:
        return f'Número: {self.__numero}, Cantidad de Habitaciones: {self.__cantHab}, Camas Grande: {self.__canCamasXL}, Camas Chicas: {self.__canCamasS}, Importe: {self.__importe}'
    
class Reserva:
    __nroReserv:int
    __nombre:str
    __nrocab:int
    __fechain:str
    __canthues:int
    __cantdias:int
    __importeSeña:float
    def __init__(self,nroreserva,nombre,nrocab,fechainicio,cantHuesped,cantDias,importeSeña):
        self.__nroReserv= nroreserva
        self.__nombre=nombre
        self.__nrocab=nrocab
        self.__fechain=fechainicio
        self.__canthues=cantHuesped
        self.__cantdias=cantDias
        self.__importeSeña=importeSeña
    def getNroReser(self):
        return self.__nroReserv
    def getNombre(self):
        return self.__nombre
    def getNroCab(self):
        return self.__nrocab
    def getFechaIn(self):
        return self.__fechain
    def getCantHues(self):
        return self.__canthues
    def getCantDias(self):
        return self.__cantdias
    def getImporteSeña(self):
        return self.__importeSeña
    def __str__(self) -> str:
        return f'Número de Reserva: {self.__nroReserv}, Nombre: {self.__nombre}, Número de Cabaña: {self.__nrocab}, Fecha de Inicio: {self.__fechain}, Cantidad de Huéspedes: {self.__canthues}, Cantidad de Días: {self.__cantdias}, Importe de Seña: {self.__importeSeña}'
    def mostrar(self, gestorCabaña, imp):
        print(f"{self.__nrocab}\t\t{gestorCabaña.getImporte(self.__nrocab)}\t{self.__cantdias}\t\t{self.__importeSeña}\t{imp}")
    
class GestorCabaña:
    __listaCabañas:np.ndarray
    __cantidad: int
    __dimension: int
    __incremento: int
    def __init__(self) -> None:
        self.__cantidad=0
        self.__dimension=10
        self.__incremento=1
        self.__listaCabañas=np.empty(self.__dimension, dtype=Cabaña)
    
    def agregarCabaña (self,unacabaña):
        if self.__cantidad==self.__dimension:
            self.__dimension+=self.__incremento
            self.__listaCabañas.rezise(self.__dimension)
        self.__listaCabañas[self.__cantidad]=unacabaña
        self.__cantidad+=1
    
    def cargar(self):
        bandera=False
        archivo=open("Cabañas.csv",'r')
        reader=csv.reader(archivo,delimiter=';')
        for fila in reader:
            if bandera is False:
                bandera=True
            else:
                self.agregarCabaña(Cabaña(int(fila[0]),int(fila[1]),int(fila[2]),int(fila[3]),float(fila[4])))
        archivo.close()
    def mostrar(self):
        for cabaña in self.__listaCabañas:
            print(cabaña)
    def canthuesped(self, gr):
        huesped = int(input("Ingrese la cantidad de huespedes: "))
        i = 0
        while i < len(self.__listaCabañas):
            cabaña = self.__listaCabañas[i]
            reservada = gr.check(cabaña.getNumero())
            if cabaña >= huesped and not reservada:
                print(f"Numero de cabaña con capacidad mayor o igual a {huesped}: N°{cabaña.getNumero()} ")
            i += 1
        
    def getImporte(self,num):
        k=True
        i=0
        while k:
            cab=self.__listaCabañas[i]
            i+=1
            if cab.getNumero()==num:
                k=False
                return cab.getImporte()
class GestorReserva:
    __listareserva: list
    def __init__(self) -> None:
        self.__listareserva=[]
    def cargar(self):
        bandera=False
        archivo=open("Reservas.csv",'r')
        reader=csv.reader(archivo,delimiter=';')
        for fila in reader:
            if bandera is False:
                bandera=True
            else:
                self.__listareserva.append(Reserva(int(fila[0]),str(fila[1]),int(fila[2]),str(fila[3]),int(fila[4]),int(fila[5]),float(fila[6])))
        archivo.close()
    def mostrar(self):
        for reserva in self.__listareserva:
            print(reserva)
    def check(self, num):
        k = False
        i = 0
        while i < len(self.__listareserva) and not k:
            reserva = self.__listareserva[i]
            if reserva.getNroReser() == num:
                k = True
            i += 1
        return k
    
    def listado(self, gc):
        fecha = str(input("Ingrese una fecha: "))
        print(f"Reservas para la fecha: {fecha}")
        print("N° Cabaña\tImporte diario\tCantidad Dias\tSeña\t\tImporte a cobrar")
        i = 0
        while i < len(self.__listareserva):
            reserva = self.__listareserva[i]
            if fecha == reserva.getFechaIn():
                importe_diario = gc.getImporte(reserva.getNroCab())
                if importe_diario is not None:
                    importe = reserva.getCantDias() * importe_diario - reserva.getImporteSeña()
                    reserva.mostrar(gc, importe)
                else:
                    print("No se encontró la cabaña")
            i += 1
   
def test():
    gc=GestorCabaña()
    gr=GestorReserva()
    gc.cargar()
    gr.cargar()
    bandera=False
    while bandera==False:
        print("-----------------Menú de opciones-----------------------")
        print("Opción 1: Cantidad huespedes")
        print("Opción 2: Listado con reservas")
        print("Opción 3: Mostrar")
        print("Opción 4: SALIR")
        opcion=int(input("Ingrese la opción: "))
        if opcion==1:
            gc.canthuesped(gr)
        if opcion==2:
            gr.listado(gc)
        if opcion==3:
            gc.mostrar()
            gr.mostrar()
        if opcion==5:
            print("Bai")
            bandera=True
    

if __name__=='__main__':
    test()