from gestor1 import gestorcancha
from gestor2 import gestoralquiler
if __name__ == '__main__':
    band=True
    gestor1 = gestorcancha()
    gestor2 = gestoralquiler()
    gestor1.carga()
    gestor2.carga()
    gestor2.ordenar()
    while band==True:
        print('Opcion 1 Listar:\n')
        print('Opcion 2:Informar tiempo alquilado\n')
        print('Opcion 3 Salir:\n')
        opcion = input('Ingrese una opcion\n')
        
        if opcion =='1':
            gestor2.listar(gestor1)
        if opcion =='2':
            id=input('Ingrese Id de una cancha\n')
            gestor2.buscar(id)
        if opcion == '3':
            band=False