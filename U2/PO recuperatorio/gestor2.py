import csv
from visualizacion import visualizacion
class gestorvisualizacion:
    __lista__=list
    def __init__(self):
        self.__lista__=[]
    def carga(self):
        band=False
        archivo=open(r"U2\PO recuperatorio\Visualizaciones.csv", 'r')
        reader = csv.reader(archivo, delimiter=';')
        for fila in reader:
            if not band:
                band=True
            else:
                vis = visualizacion (int(fila[0]),str(fila[1]),str(fila[2]),str(fila[3]),int(fila[4]))
                self.__lista__.append(vis)
    def obt(self, d):
        total = 0
        i = 0
        while i < len(self.__lista__):
            vis = self.__lista__[i]
            if vis.getidm() == d:
                total += vis.getmin()
            i += 1
        print(f"La cantidad de minutos es: {total}")

    def corroborar(self,gestor1):
        i = 0
        while i < len(self.__lista__):
            objeto1 = self.__lista__[i]
            j= i +1
            while j < len(self.__lista__):
                objeto2 = self.__lista__[j]
                if objeto1==objeto2 :
                    mi = gestor1.verificar(objeto1.getidm())
                    print(f"Apellido y Nombre: {mi.getnya()}, Correo: {mi.getcorreo()}")
                j += 1
            i += 1