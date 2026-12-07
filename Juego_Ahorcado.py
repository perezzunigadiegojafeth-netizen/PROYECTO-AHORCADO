import random
from Palabra import Palabra
from Tablero import Tablero
from Estadisticas import Estadisticas


class Juego_Ahorcado:
    MAX_ERRORES = 6

    PALABRAS_FACILES = [
    "Byte", "Bit", "Cpu", "Ram", "Red", 
    "Dato", "Puerto", "Disco", "Cable", "Wifi", "Teclado"
]
    PALABRAS_MEDIAS =[
    "Variable", "Algoritmo", "Funcion", "Arreglo", "Sintaxis", 
    "Objeto", "Binario", "Matriz", "Puntero", "Servidor", "Terminal"
]
    PALABRAS_DIFICILES = [
    "Compilador", "Recursivo", "Polimorfismo", "Herencia", "Abstraccion", 
    "Encapsulamiento", "Concurrencia", "Criptografia", "Arquitectura", "Depuracion", "Asíncrono"
]

    def __init__(self):
        self.__dificultad = None
        self.__errores = 0
        self.__palabra_seleccionada = None
        self.__tablero = None
        self.__estadisticas = Estadisticas()
        self.__resultado_registrado = False

    def seleccionar_dificultad(self,dificultad):
        if isinstance(dificultad,str) and len(dificultad.strip()) > 0 and dificultad.strip().capitalize() in ["Facil","Media","Dificil"]:
            dificultad_for = dificultad.strip().capitalize()
            self.__dificultad = dificultad_for
            return True
        else:
            return False

    def seleccionar_palabra(self):
        match self.__dificultad:
            case "Facil":
                seleccion = random.choice(self.PALABRAS_FACILES)
            
            case "Media":
                seleccion = random.choice(self.PALABRAS_MEDIAS)
            
            case "Dificil":
                seleccion = random.choice(self.PALABRAS_DIFICILES)

            case _:
                return False

        palabra = Palabra(seleccion)
        self.__palabra_seleccionada = palabra
        self.__tablero = Tablero(self.__palabra_seleccionada)
        return True

    def intentar_letra(self, letra):
        if self.__palabra_seleccionada is None or self.verificar_derrota() or self.verificar_victoria():
            return None
        if not self.__palabra_seleccionada.registrar_letra(letra):
            return None
        encontrada = self.__palabra_seleccionada.buscar_letra(letra)
        if not encontrada:
            self.__errores += 1
            return False
        return True

    def verificar_derrota(self):
        if self.__errores >= self.MAX_ERRORES:
            return True
        return False

    def verificar_victoria(self):
        if self.__palabra_seleccionada is None:
            return False
        return self.__palabra_seleccionada.palabra_descubierta()

    def mostrar_tablero(self):
        if self.__tablero is None:
            return None
        self.__tablero.mostrar_ahorcado(self.__errores)
        self.__tablero.mostrar_palabra()

    def iniciar_partida(self):
        if self.__dificultad is None:
            return False
        self.__resultado_registrado = False
        self.__errores = 0
        return self.seleccionar_palabra()

    def finalizar_partida(self):
        if self.__resultado_registrado:
            return None

        if self.verificar_victoria():
            puntos = self.__estadisticas.calcular_puntos(self.__dificultad, self.__errores)
            self.__estadisticas.registrar_resultado(True, puntos)
            self.__resultado_registrado = True
            return puntos

        elif self.verificar_derrota():
            self.__estadisticas.registrar_resultado(False, 0)
            self.__resultado_registrado = True
            return 0

        return None

    def obtener_errores(self):
        return self.__errores

    def obtener_palabra_secreta(self):
        if self.__palabra_seleccionada is None:
            return None
        return self.__palabra_seleccionada.get_palabra_secreta()

    def obtener_estadisticas(self):
        return self.__estadisticas.estadisticas_jugador()

    def obtener_mejores_puntuaciones(self):
        return self.__estadisticas.ordenar_burbuja()

    def obtener_letras_utilizadas(self):
        if self.__palabra_seleccionada is None:
            return []
        return self.__palabra_seleccionada.obtener_letras_utilizadas()