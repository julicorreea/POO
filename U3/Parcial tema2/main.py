from Classgestorvehiculo import GestorVehiculo
if __name__=="__main__":                           
    band=True
    gestor1=GestorVehiculo([])
    gestor1.carga()
    while band==True:
        print('Opcion 1:Agregar vehiculo\n')
        print('Opcion 2:Encontrar por posicion\n')
        print('Opcion 3:Mostrar cantidad\n')
        print('Opcion 4:Listar\n')
        print('Opcion 5:Salir:\n')
        opcion = input('Ingrese una opcion\n')
        
        if opcion =='1':
            gestor1.agregar()
        if opcion =='2':
            pos=int(input('Ingrese una posicion\n'))
            gestor1.encontrar(pos)
        if opcion == '3':
            gestor1.contador()
        if opcion == '4':
            gestor1.listar()
        if opcion == '5':
            band=False