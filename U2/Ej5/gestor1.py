from equipo import equipo
import csv
class gestorequipo:
    __lista__=[]
    def __init__(self,lista):
        self.__lista__=lista
    def getlista(self):
        return self.__lista__
    def carga(self):
        band=False
        archivo=open(r"U2\Ej5\equipos2024.csv", 'r')
        reader = csv.reader(archivo, delimiter=',')
        for fila in reader:
            if not band:
                band=True
            else:
                equi = equipo (int(fila[0]),str(fila[1]),int(fila[2]),int(fila[3]),int(fila[4]),int(fila[5]))
                self.__lista__.append(equi)
    def buscar(self,e,gestor2):
        band=False
        i=0
        while not band and i<len(self.__lista__):
            equi=self.__lista__[i]
            i=i+1
            if equi.getnom()==e:
                band=True
                j=0
                while j<len(gestor2.__lista__):
                    fech=gestor2.__lista__[j]
                    j=j+1
                    if equi.getid()==fech.getidlocal():
                        print(f'Equipo:{equi.getnom()}')
                        print(f'Fecha:{fech.getfecha()}')
                        fav=equi.getgolf()+fech.getgoll()
                        print(f'Goles a Favor:{fav}')
                        con=equi.getgolesc()+fech.getgolvis()
                        print(f'Goles en Contra:{con}')
                        dif= fav - con
                        print(f'Diferencia de Goles:{dif}')
                        ...
                        print(f'Puntos:{equi.getpuntos()}')
                        '''print(f'Totales:{}')'''
                    elif equi.getid()==fech.getidvis():
                        print(f'Equipo:{equi.getnom()}')
                        print(f'Fecha:{fech.getfecha()}')
                        fav=equi.getgolf()+fech.getgolvis()
                        print(f'Goles a Favor:{equi.getgolf()}')
                        con=equi.getgolesc()+fech.getgoll()
                        print(f'Goles en Contra:{equi.getgolesc()}')
                        dif= con-fav
                        print(f'Diferencia de Goles:{equi.getdif()}')
                        print(f'Puntos:{equi.getpuntos()}')
    def actualizar(self,gestor2):
        band=False
        i=0
        puntos:int
        while not band and i<len(self.__lista__):
            equi=self.__lista__[i]
            i=i+1
            j=0
            while j<len(gestor2.__lista__):
                fech=gestor2.__lista__[j]
                j=j+1
                if equi.getid()==fech.getidlocal():
                    equi.setgolf(fech.getgoll())
                    equi.setgolesc(fech.getgolvis())
                    equi.setdif(equi.getgolf(),equi.getgolesc())
                    if equi.__golf__ > equi.__golesc__:
                        puntos=equi.getpuntos()+3
                        equi.setpuntos(puntos)
                    elif equi.__golf__ < equi.__golesc__:
                        puntos=equi.getpuntos()+0
                        equi.setpuntos(puntos)
                    elif equi.__golf__ == equi.__golesc__:
                        puntos=equi.getpuntos()+1
                        equi.setpuntos(puntos)
                elif equi.getid()==fech.getidvis():
                    equi.setgolesc(fech.getgoll())
                    equi.setgolf(fech.getgolvis())
                    equi.setdif(equi.getgolf(),equi.getgolesc())
                    if equi.__golf__ > equi.__golesc__:
                        puntos=equi.getpuntos()+3
                        equi.setpuntos(puntos)
                    elif equi.__golf__ < equi.__golesc__:
                        puntos=equi.getpuntos()+0
                        equi.setpuntos(puntos)
                    elif equi.__golf__ == equi.__golesc__:
                        puntos=equi.getpuntos()+1
                        equi.setpuntos(puntos)
    def muestra(self):
        for equipo in self.__lista__:
            print(equipo)