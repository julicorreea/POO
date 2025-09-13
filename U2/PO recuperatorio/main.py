from gestor1 import gestormiembro
from gestor2 import gestorvisualizacion
if __name__ == '__main__':
    band=True
    gestor1 = gestormiembro()
    gestor2 = gestorvisualizacion()
    gestor1.carga()
    gestor2.carga()
    while band==True:
        print('Opcion 1\n')
        print('Opcion 2\n')
        print('Opcion 3 Salir:\n')
        opcion = input('Ingrese una opcion\n')
        if opcion=='1':
            gestor1.buscar(gestor2)
        if opcion == '2':
            gestor2.corroborar(gestor1)
        if opcion == '3':
            band=False