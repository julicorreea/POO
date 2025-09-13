import csv
from Gestor1 import gestorcliente
from Gestor2 import gestormovimiento
if __name__ == '__main__':
    band=True
    gestor1 = gestorcliente()
    gestor2 = gestormovimiento()
    gestor1.carga()
    gestor2.carga()
    
    while band==True:
        print('Opcion 1: Ordenar\n')
        print('Opcion 2: Buscar numero de tarjeta\n')
        print('Opcion 3: Actualizar Saldo\n')
        print('Opcion 4: Salir\n')
        opcion = input('Ingrese una opcion\n')

        if opcion == '1':
            gesmovordenado= sorted(gestor2.__lista__)
            for gestor2 in gesmovordenado:
                print(f"Nro Tarjeta: {gestor2.getnumtar()}, Fecha: {gestor2.getfecha()}, Desc: {gestor2.getdescrip()}")
        if opcion =='2':
            n=input('Ingrese un numero de tarjeta\n')
            gestor2.buscar(n,gestor1)
        if opcion =='3':
            d = input('Ingrese un dni\n')
            gestor2.actualizar(d,gestor1)
        if opcion == '4':
            band=False