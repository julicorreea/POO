from ClassObjectEncoder import ObjectEncoder

class Respositorio:
    def __init__(self):
        self.__jugg = ObjectEncoder('pysimonpuntajes.json') # Crea una instancia de ObjectEncoder
        diccionario = self.__jugg.leer_json_archivo()# Lee el archivo JSON y carga su contenido en un diccionario
        self.__manejador = self.__jugg.decodificar_diccionario(diccionario)# Decodifica el diccionario en objetos de gestión de datos

    def obtenerlista(self):
        return self.__manejador.getlista()
    
    def agregarjugador(self, nombre, puntaje, fecha_hora, nivel):
        self.__manejador.agregar_jugador(nombre, puntaje, fecha_hora, nivel)# Agrega un nuevo jugador a la lista de jugadores
        self.grabar_datos()# Guarda los datos actualizados en el archivo JSON
        
    def grabar_datos(self):
        self.__jugg.guardar_json_archivo(self.__manejador.toJSON())# Guarda los datos de los jugadores en el archivo JSON