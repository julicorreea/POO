from alquiler import alquiler
import csv
class gestoralquiler:
    __lista__=list
    def __init__(self):
        self.__lista__=[]
    def carga(self):
        band=False
        archivo=open(r"C:\Users\User\Desktop\Juli\Facu\POO\U2\PO tema2\Alquiler.csv", 'r')
        reader = csv.reader(archivo, delimiter=';')
        for fila in reader:
            if not band:
                band=True
            else:
                alq = alquiler (str(fila[0]),str(fila[1]),int(fila[2]),int(fila[3]),int(fila[4]))
                self.__lista__.append(alq)
    def ordenar(self):
        self.__lista__ = sorted(self.__lista__, reverse=True)
        
    def listar(self,gestor1):
        band=False
        i=0
        acumtotal=0
        print('Hora  /ID Cancha  /Duracion Alquiler  /Importe por Hora  /Importe Alquiler\n')
        while not band and i<len(self.__lista__):
            alq=self.__lista__[i]
            j=0
            while j<len(gestor1.__lista__):
                can=gestor1.__lista__[j]
                if alq.getidcancha() == can.getid():
                    imptotal=can.getimporte()*(alq.getdurac()/60)
                    acumtotal += imptotal 
                    print(f'{alq.gethora()}:{alq.getmin()}       {can.getid()}             {alq.getdurac()}              {can.getimporte()}              {imptotal}')
                j=j+1
            i=i+1
        print(f'                                         Total recaudado: ${acumtotal}')
    def buscar(self,id):
        total_minutos = 0
        i = 0
        while i < len(self.__lista__):
            if self.__lista__[i].getidcancha() == id:
                total_minutos += self.__lista__[i].getdurac()
            i += 1
        print(f'La cancha con ID {id} estuvo alquilada un total de {total_minutos} minutos.')
        
        