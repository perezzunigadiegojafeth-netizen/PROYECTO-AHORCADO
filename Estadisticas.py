
class Estadisticas:
    def __init__(self):
        self.__victorias = 0
        self.__derrotas = 0
        self.__puntos = []

    def registrar_resultado(self,resultado,puntos):
        if isinstance(resultado, bool) and isinstance(puntos, int) and not isinstance(puntos,bool) and puntos >= 0:
            if resultado:
                self.__victorias +=1
                self.__puntos.append(puntos)
            else:
                self.__derrotas +=1
                self.__puntos.append(0)
            return True
        else:
            return False          

    def calcular_puntos(self,dificultad,errores):
        if isinstance(dificultad,str) and dificultad.capitalize().strip() in ["Facil","Media","Dificil"] and not isinstance(errores,bool) and isinstance(errores,int) and  0<= errores <= 6:
            dificultad_l = dificultad.capitalize().strip()
            if errores == 6:
                puntos = 0
                return puntos
            if dificultad_l == "Facil":
                bonus_base = 50
                bonificacion = 10
            elif dificultad_l == "Media":
                bonus_base = 100
                bonificacion = 20
            elif dificultad_l == "Dificil":
                bonus_base = 150
                bonificacion = 30   
            puntos = bonus_base +(6-errores)*bonificacion
            return puntos
        else:
            return False

    def ordenar_burbuja(self):
        lista = self.__puntos.copy()
        n = len(lista)

        for i in range(n-1):
            for j in range(n-i-1):
                if lista[j] < lista[j+1]:
                    aux = lista[j]
                    lista[j] = lista[j+1]
                    lista[j+1] = aux
        return lista

    def estadisticas_jugador(self):
        if self.__victorias + self.__derrotas == 0:
            porcentaje_victorias = 0
        else:
            porcentaje_victorias = round(self.__victorias/( self.__victorias + self.__derrotas)*100,2)

        estadisticas = {
            "Victorias": self.__victorias,
            "Derrotas": self.__derrotas,
            "Partidas Jugadas": self.__victorias + self.__derrotas,
            "Porcentaje Victorias": porcentaje_victorias
        }
        return estadisticas
    
    