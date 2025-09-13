import csv
from claseReserva import Reserva
class gestorReserva:
    __gestor:list

    def __init__(self) -> None:
        self.__gestor=[]

    def carga(self):
        archivo=open("practicas\\recu practica2\\Reservas.csv")
        reader=csv.reader(archivo, delimiter=";")
        band=True
        for fila in reader:
            if band:
                band=False
            else:
                reserva=Reserva(int(fila[0]), fila[1], int(fila[2]), fila[3], int(fila[4]), int(fila[5]), float(fila[6]))
                self.__gestor.append(reserva)

    def mostrar(self):
        for res in self.__gestor:
            print(res)

    def checkReserva(self, num):
        k=False
        for reserva in self.__gestor:
            if reserva.getNum()==num:
                k=True
        return k

    def mostrarFechas(self, gestorCabaña):
        fecha=input("Ingrese una fecha: ")
        print("N° Cabaña\tImporte diario\tCantidad Dias\tSeña\t\tImporte a cobrar")
        for res in self.__gestor:
            if fecha==res.getFecha():
                "Importe a cobrar = Cantidad de días * importe por día de la cabaña - importe de la seña"
                imp=res.getDias()*gestorCabaña.getImpt(res.getNum())-res.getSeña()
                res.mostrar(gestorCabaña, imp)