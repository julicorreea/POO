from fecha import fecha
import csv
class gestorfecha:
    __lista__=[]
    def __init__(self,lista):
        self.__lista__=lista
    def carga(self):
        band=False
        archivo=open(r"U2\Ej5\fechasFutbol.csv", 'r')
        reader = csv.reader(archivo, delimiter=',')
        for fila in reader:
            if not band:
                band=True
                for fila in reader:
                    fech = fecha(str(fila[0]), int(fila[1]), int(fila[2]), int(fila[3]), int(fila[4]))
                    self.__lista__.append(fech)
    