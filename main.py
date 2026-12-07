from Juego_Ahorcado import Juego_Ahorcado
import os

def limpiar_pantalla():
    os.system('cls' if os.name == "nt" else 'clear')
        

def menu():
    print("### BIENVENIDOS AL JUEGO DEL AHORCADO ###")
    print("1.Jugar")
    print("2.Ver estadisticas")
    print("3.Mejores puntuaciones")
    print("4.Salir")

def mostrar_estadisticas(juego):
    stats = juego.obtener_estadisticas()
    for nombre_stat, stat in stats.items():
        print(nombre_stat,stat)


def Jugar_Juego(juego):
    while True:
        print("1.Facil")
        print("2.Media")
        print("3.Dificil")
        print("4.Volver al menu principal")
        try:
            opcion = int(input("Seleccione una opcion del 1 al 4 "))
        except ValueError:
            print("Favor de seleccionar una entrada valida ")
            continue
        match opcion:
            case 1:
                juego.seleccionar_dificultad("Facil")
                juego.iniciar_partida()
                break
            case 2:
                juego.seleccionar_dificultad("Media")
                juego.iniciar_partida()
                break
            case 3:
                juego.seleccionar_dificultad("Dificil")
                juego.iniciar_partida()
                break
            case 4: 
                return
            case _:
                print("Opcion invalidad intenta de nuevo")
    mensaje = ""
    while True:
        limpiar_pantalla()
        juego.mostrar_tablero()
        print(f"Errores: {juego.obtener_errores()} de 6")
        print(f"Letras utilizadas {", ".join(juego.obtener_letras_utilizadas())}")
        print(mensaje)
        if juego.verificar_victoria()  or juego.verificar_derrota():
            if juego.verificar_victoria():
                puntos = juego.finalizar_partida()
                print(f"Ganaste Esta es tu puntuacion: {puntos}")
                input("Presione enter para volver al menu")
            else:
                juego.finalizar_partida()
                print("Perdiste contra el sistema jaja, ganaste cero puntos")
                print(juego.obtener_palabra_secreta())
                input("Presione enter para volver al menu")
            return

        letra = input("Escriba la letra que crea que se encuentra en la palabra ")
        intento = juego.intentar_letra(letra)
        if intento:
            mensaje = "Encontraste una palabra"
        elif intento is None:
            mensaje = "La letra es invalida o ya fue usada"
        else:
            mensaje = "Lastima esa letras no se encuentra "
        
def mostrar_mejores_puntuaciones(juego):
    puntuaciones = juego.obtener_mejores_puntuaciones()
    if len(puntuaciones) == 0:
        print("Todavia no hay puntaciones registradas")
        return
    posiciones = ["Mejor puntuacion","Segunda Mejor Puntuacion", "Tercera mejor Puntuacion"]
    for pos,puntos in enumerate(puntuaciones[:3]):
        print(f"{posiciones[pos]}: {puntos}")



def main():
    juego = Juego_Ahorcado()
    while True:
        limpiar_pantalla()
        menu()
        try:
            opcion = int(input("Seleccione una opcion del 1 al 4 "))
        except ValueError:
            print("Favor de seleccionar una entrada valida ")
            continue

        match opcion:
            case 1:
                Jugar_Juego(juego)
            case 2:
                mostrar_estadisticas(juego)
                input("Presione enter para seguir")
            case 3:
                mostrar_mejores_puntuaciones(juego)
                input("Presione enter para seguir")
            case 4:
                print("Finalizando programa...")
                break
            case _:
                print("Esa opcion no es valida")



if __name__ == "__main__":
    main()
