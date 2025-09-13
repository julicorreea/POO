import csv
from alquiler import Alquiler

class GestorAlquiler:
    __listaAlquiler: list
    def __init__(self) -> None:
        self.__listaAlquiler=[]
    def cargar(self):
        bandera=False
        archivo=open("Alquiler.csv",'r')
        reader=csv.reader(archivo,delimiter=';')
        for fila in reader:
            if bandera is False:
                bandera=True
            else:
                self.__listaAlquiler.append(Alquiler(str(fila[0]),str(fila[1]),int(fila[2]),int(fila[3]),int(fila[4])))
        archivo.close()
    def mostrar(self):
        for alquiler in self.__listaAlquiler:
            print(alquiler)
            
    def ordenar(self):
        self.__listaAlquiler = sorted(self.__listaAlquiler,reverse=True)

    def emitirlistado(self, gestor_canchas):
        print("Encabezado")
        i = 0
        acumtotal=0
        print("Hora       Id de Cancha       Duración alquiler   Importe por hora  Importe alquiler")
        total_recaudado = 0
        while i < len(self.__listaAlquiler):
            alq = self.__listaAlquiler[i]
            j = 0
            while j < gestor_canchas._GestorCanchas__cantidad:
                cancha = gestor_canchas._GestorCanchas__listacanchas[j]
                if alq.getidcancha() == cancha.getId():
                    importetotal = cancha.getImporte() * (alq.getduracion() / 60)
                    acumtotal += importetotal 
                    print(f'{alq.gethoras()}:{alq.getminutos()}     {cancha.getId()}                {alq.getduracion()}                    {cancha.getImporte()}            {importetotal}')
                j += 1
            i += 1
        print(f'                                                    Total recaudado: ${acumtotal}')
    
    def mostrar_total_minutos(self, id_cancha):
        total_minutos = 0
        i = 0
        while i < len(self.__listaAlquiler):
            if self.__listaAlquiler[i].getidcancha() == id_cancha:
                total_minutos += self.__listaAlquiler[i].getduracion()
            i += 1
        print(f'La cancha con ID {id_cancha} estuvo alquilada un total de {total_minutos} minutos.')
