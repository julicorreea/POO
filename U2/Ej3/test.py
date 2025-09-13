from clase import Gestor
def prueba():
    gestor = Gestor()  # Crear una instancia de la clase Gestor
    band = True
    while band:
        print('\nMenu de opciones\n')
        print('Opcion 1: Pagar Factura\n')
        print('Opcion 2: Calcular Facturacion por sucursal\n')
        print('Opcion 3: Mayor Recaudacion\n')
        print('Opcion 4: Menor Recaudacion:\n')
        print('Opcion 5: Recaudacion Total:\n')
        print('Opcion 6: Salir\n')  # Agregamos una opción para salir
        opcion = input('Seleccione un numero: ')
        
        if opcion == '1':
            dia = int(input('Ingrese dia de la semana: '))
            sucursal = int(input('Ingrese numero de sucursal: '))
            importe = float(input('Ingrese importe de la factura: '))
            gestor.carga(dia, sucursal, importe)
        elif opcion == '2':
            sucursal = int(input('Ingrese numero de sucursal:'))
            gestor.sumar(sucursal)
        elif opcion == '3':
            dia == int(input('Ingrese dia de la semana:'))
            gestor.maximo(dia)
        elif opcion == '4':
            gestor.menor()
        elif opcion == '5':
            gestor.montototal 
        elif opcion == '6':
            band = False  # Salir del bucle cuando el usuario seleccione la opción 4
        else:
            print("Opción no válida. Intente nuevamente.")
            
