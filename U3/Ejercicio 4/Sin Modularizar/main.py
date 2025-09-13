import csv

class Publicaciones: 
    __titulo:str
    __categoria:str
    __precio:float
    def __init__(self,titulo,catego,precio):
        self.__titulo=titulo
        self.__categoria=catego
        self.__precio=precio
    def gettitulo (self):
        return self.__titulo
    def getcategoria (self):
        return self.__categoria
    def getprecio(self):
        return self.__precio
    def __str__(self) -> str:
        return f'TITULO: {self.__titulo}, CATEGORIA: {self.__categoria}, PRECIO: {self.__precio}'
    def mostrar (self): 
        print(f"---{self.__categoria}---, Titulo: {self.__titulo} , Precio: ${self.__precio}")

class Libro(Publicaciones):
    __nombre:str
    __fecha:str
    __cantpag:int
    def __init__(self, titulo, catego, precio, nombre, fecha, cantp):
        super().__init__(titulo, catego, precio)
        self.__nombre = nombre
        self.__fecha = fecha
        self.__cantpag = cantp
    def getnom(self):
        return self.__nombre
    def getfecha(self):
        return self.__fecha
    def getcantp(self):
        return self.__cantpag
    def __str__(self):
        return super().__str__() + f', NOMBRE: {self.__nombre}, FECHA: {self.__fecha}, CANTIDAD PAGINAS: {self.__cantpag}'
    def mostrar(self):
        super().mostrar()
        print(f"Nombre: {self.__nombre}, Fecha: {self.__fecha}, Cantidad de paginas: {self.__cantpag}")

        
class Cd(Publicaciones):
    __tiempo:int
    __narrador:str
    def __init__(self, titulo, catego, precio, tiempo, narrador):
        super().__init__(titulo, catego, precio)
        self.__tiempo = tiempo
        self.__narrador = narrador
    def gettiempo(self):
        return self.__tiempo
    def getnarrador(self):
        return self.__narrador
    def __str__(self):
        return super().__str__() + f', TIEMPO: {self.__tiempo}, NARRADOR: {self.__narrador}'
    def mostrar(self):
        super().mostrar()
        print(f"Tiempo: {self.__tiempo}min , Narrador: {self.__narrador}")

        
class Nodo:
    __publicacion: Publicaciones
    __siguiente:object
    def __init__(self,p) -> None:
        self.__publicacion=p
        self.__siguiente=None
    def setsiguiente (self, siguiente):
        self.__siguiente=siguiente
    def getsiguiente(self):
        return self.__siguiente
    def getdato(self):
        return self.__publicacion
    
class Lista:
    __comienzo: Nodo
    def __init__(self) -> None:
        self.__comienzo = None
        
    def listar(self):
        aux = self.__comienzo
        while aux is not None:
            aux.getdato().mostrar()
            aux = aux.getsiguiente()
            
    def cargar(self):
        bandera = False
        with open(r"Ejercicio 4\Sin Modularizar\publicaciones.csv", 'r', encoding='utf-8') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            for fila in reader:
                if not bandera:
                    bandera = True
                else:
                    if fila[6] == '':
                        publicacion = Libro(fila[0], fila[1], float(fila[2]), fila[3], fila[4], int(fila[5]))
                    else:
                        publicacion = Cd(fila[0], fila[1], float(fila[2]),float(fila[6]),fila[7])
                    nodo = Nodo(publicacion)
                    nodo.setsiguiente(self.__comienzo)
                    self.__comienzo = nodo
    def mostrarPOS(self,pos):
        aux=self.__comienzo
        cont=0
        while aux is not None:
            if cont==pos:
                publicacion=aux.getdato()
                if isinstance(publicacion,Libro):
                    print(f"En la posicion {pos} hay un libro.") 
                elif isinstance(publicacion,Cd):
                    print(f"En la posicion {pos} hay un CD.")
                else:
                    print(f"En la posicion {pos} hay una publicación desconocida")
                return
            aux=aux.getsiguiente()
            cont+=1
        print(f"No se encontro ninguna publicacion en la posicion {pos}")
    def cantidad(self):
        aux=self.__comienzo
        cont1=0
        cont2=0
        while aux is not None:
            publicacion=aux.getdato()
            if isinstance(publicacion,Libro):
                cont1+=1
            elif isinstance(publicacion,Cd):
                cont2+=1
            aux=aux.getsiguiente()
        print(f"La cantidad de publicaciones del tipo Libro son: {cont1}")
        print(f"La cantidad de publicaciones de tipo Audio son: {cont2}")
        

def test():
    lista=Lista()
    lista.cargar()
    bandera=False
    while bandera==False:
        print("""
                                    Menú De Opciones
                    -->[1] Listar publicaciones cargadas
                    -->[2] Dada una posición de la lista: Mostrar por pantalla qué tipo de publicación se encuentra almacenada endicha posición 
                    -->[3] Mostrar la cantidad de publicaciones de cada tipo.
                    -->[0] SALIR""")
        
        opcion=int(input("Ingresa la opcion: "))
        if opcion==1:
            lista.listar()
        if opcion==2:
            pos=int(input("Ingrese la posicion de la lista: "))
            lista.mostrarPOS(pos)
        if opcion==3:
            lista.cantidad()
        if opcion==0:
            bandera=True
            


if __name__ == "__main__":
    test()