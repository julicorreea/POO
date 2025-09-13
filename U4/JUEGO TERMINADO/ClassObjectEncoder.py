import datetime
import json
from ClassGestorJugador import GestorJugador
from ClassJugador import Jugador

class ObjectEncoder:
    def __init__(self, path_archivo):
        self.__path_archivo = path_archivo#La ruta del archivo JSON.

    def decodificar_diccionario(self, d):#creamos el diccionario con todos los atributos necesarios
        if '__class__' not in d:
            return d
        else:
            class_name = d['__class__']
            class_ = eval(class_name)
            if class_name == 'GestorJugador':
                jugadores = d['jugadores']
                jugadores_obj = class_()
                for jugador in jugadores:
                    atributos = jugador['__atributos__']
                    nombre = atributos['nombre']
                    puntaje = atributos['puntaje']
                    fecha_hora = atributos['fecha_hora']
                    nivel=atributos['nivel']
                    jugadores_obj.agregar_jugador(nombre, puntaje, fecha_hora,nivel)
                return jugadores_obj

    def guardar_json_archivo(self, diccionario):
        #Intenta abrir el archivo en modo escritura y guardar el diccionario en formato JSON
        print("Guardando archivo JSON...")
        try:
            with open(self.__path_archivo, 'w', encoding='UTF-8') as destino:
                json.dump(diccionario, destino, indent=4)
            print("Archivo JSON guardado correctamente")
        except Exception as e:
            print("Error al guardar archivo JSON:", e)

    def leer_json_archivo(self):
        #Lee un archivo JSON y retorna su contenido como un diccionario.
        try:
            with open(self.__path_archivo, encoding='UTF-8') as fuente:
                diccionario = json.load(fuente)
            return diccionario
        except FileNotFoundError:
            return dict(__class__='GestorJugador', jugadores=[])

    def default_encoder(self, obj):
        if isinstance(obj, datetime.datetime):
            return obj.strftime("%Y-%m-%d %H:%M:%S")
        else:
            return obj.toJSON()