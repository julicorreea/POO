import csv
class equipo:
    __id__:int
    __nom__:str
    __golf__:int
    __golesc__:int
    __dif__:int
    __puntos__:int
    def __init__(self,id,nom,golf,golsec,dif,puntos) -> None:
        self.__id__=id
        self.__nom__=nom
        self.__golf__=golf
        self.__golesc__=golsec
        self.__dif__=dif
        self.__puntos__=puntos
    def __str__(self):
        return f'id:{self.__id__}\n nom:{self.__nom__}\n golf:{self.__golf__}\n golesc:{self.__golesc__}\ndif:{self.__dif__}\npuntos:{self.__puntos__}\n ___'
    def getid(self):
        return self.__id__
    def getnom(self):
        return self.__nom__
    def getgolf(self):
        return self.__golf__
    def getgolesc(self):
        return self.__golesc__
    def getdif(self):
        return self.__dif__
    def getpuntos(self):
        return self.__puntos__
    def setgolf(self,goles):
        self.__golf__=+goles
    def setgolesc(self,goles):
        self.__golesc__=+goles
    def setdif(self,g,c):
        self.__dif__=g-c
    def setpuntos(self,puntos):
        self.__puntos__=puntos
    def __gt__(self, other):
        if self.getpuntos()==other.getpuntos():
            return self.getdif()> other.getdif()
        elif self.getdif()==other.getdif():
            return self.golf>other.golf()
        
class fecha:
    __fecha__:str
    __idlocal__:int
    __idvis__:int
    __goll__:int
    __golvis__:int
    def __init__(self,fecha,idlocal,idvis,goll,golvis):
        self.__fecha__=fecha
        self.__idlocal__=idlocal
        self.__idvis__=idvis
        self.__goll__=goll
        self.__golvis__=golvis
    def __str__(self):
        return f'fecha:{self.__fecha__}\n idlocal:{self.__idlocal__}\n idvis:{self.__idvis__}\n goll:{self.__goll__}\ngolvis:{self.__golvis__}\n___'
    def getfecha(self):
        return self.__fecha__
    def getidlocal(self):
        return self.__idlocal__
    def getidvis(self):
        return self.__idvis__
    def getgoll(self):
        return self.__goll__
    def getgolvis(self):
        return self.__golvis__

class gestorequipo:
    __lista__=[]
    def __init__(self,lista):
        self.__lista__=lista
    def getlista(self):
        return self.__lista__
    def carga(self):
        band=False
        archivo=open(r"Ej5\equipos2024.csv", 'r')
        reader = csv.reader(archivo, delimiter=',')
        for fila in reader:
            if not band:
                band=True
            else:
                equi = equipo (int(fila[0]),str(fila[1]),int(fila[2]),int(fila[3]),int(fila[4]),int(fila[5]))
                self.__lista__.append(equi)
    def buscar(self,e):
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
    def actualizar(self):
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
    
class gestorfecha:
    __lista__=[]
    def __init__(self,lista):
        self.__lista__=lista
    def carga(self):
        band=False
        archivo=open(r"Ej5\fechasFutbol.csv", 'r')
        reader = csv.reader(archivo, delimiter=',')
        for fila in reader:
            if not band:
                band=True
                for fila in reader:
                    fech = fecha(str(fila[0]), int(fila[1]), int(fila[2]), int(fila[3]), int(fila[4]))
                    self.__lista__.append(fech)
    
if __name__ == '__main__':
    band=True
    gestor1 = gestorequipo([])
    gestor2 = gestorfecha([])
    gestor1.carga()
    gestor2.carga()
    ordenado = sorted(gestor1.__lista__,reverse=True)
    while band==True:
        print('Opcion 1:Obtener un listado\n')
        print('Opcion 2:Actualizar tabla\n')
        print('Opcion 3:Ordenar\n')
        print('Opcion 4: Salir\n')
        opcion = input('Ingrese una opcion\n')
        
        if opcion =='1':
            e = input('Ingrese un equipo\n')
            gestor1.buscar(e)
        if opcion =='2':
            gestor1.actualizar()
        if opcion == '3':
            gestor1.muestra()
    