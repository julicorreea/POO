from gestor1 import gestorequipo
from gestor2 import gestorfecha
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
            gestor1.buscar(e,gestor2)
        if opcion =='2':
            gestor1.actualizar(gestor2)
        if opcion == '3':
            gestor1.muestra()
    