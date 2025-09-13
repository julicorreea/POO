from classpublicacion import publicacion
from classlibro import libro 
from classcd import cd
from classnodo import nodo
from classlista import lista
if __name__ == '__main__':
    e=lista()
    e.agregarpublicacion()
    band=True
    while band==True:
        print('Opcion 1: Listar\n')
        print('Opcion 2: Encontrar posicion\n')
        print('Opcion 3: Mostrar cantidad\n')
        print('Opcion 4: Salir:\n')
        opcion = input('Ingrese una opcion\n')
        if opcion =='1':
            e.listar()
        if opcion =='2':
            pos=int(input('Ingrese una posicion\n'))
            e.encontrar(pos)
        if opcion =='3':
            e.contador()
        if opcion == '4':
            band=False