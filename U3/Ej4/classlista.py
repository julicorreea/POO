import csv
from classnodo import nodo
from classcd import cd
from classlibro import libro
class lista: ##lista de nodos, funciona como un gestor de ambas clases
    __comienzo: nodo ##el comienzo de la lista con la cual podemos accederla
    def __init__(self):
        self.__comienzo=None
    def agregarpublicacion(self):
        bandera = False
        with open(r"U3\Ej4\ejercicio4.csv", 'r') as archivo:
            reader = csv.reader(archivo, delimiter=',')
            for fila in reader:
                if not bandera:
                    bandera = True
                else:
                    if fila[6]=='':
                        mov = libro(fila[0],fila[1],float(fila[2]),fila[3],fila[4],fila[5])
                    else:
                        mov = cd (fila[0],fila[1],float(fila[2]),int(fila[6]),fila[7])
                    n=nodo(mov)
                    n.setsiguiente(self.__comienzo) ##va moviendo el primero de la lista al siguiente lugar y el nuevo se guarda al comienzo
                    self.__comienzo= n
    def listar (self):
        aux=self.__comienzo
        while aux is not None:
            aux.getpubli().mostrar()
            aux=aux.getsiguiente()
            
    def encontrar(self,pos):
        aux=self.__comienzo
        cont=0
        while aux is not None:
            if cont==pos-1:
                if isinstance (aux.getpubli(),libro):
                    print(f"En la posicion {pos} hay un libro")
                elif isinstance (aux.getpubli(),cd):
                    print(f'En la posicion {pos} hay un cd')
                return
            aux=aux.getsiguiente()
            cont+=1
        print('No se encontraron publicaciones')
    def contador(self):
        aux=self.__comienzo
        cont=0
        acum=0
        while aux is not None:
            publicacion=aux.getpubli()
            if isinstance (aux.getpubli(),libro):
                cont+=1
            elif isinstance (aux.getpubli(),cd):
                acum+=1
            aux=aux.getsiguiente()
        print(f'Hay {cont} libro/s y hay {acum} cd/s')
