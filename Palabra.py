
class Palabra:
    def __init__(self,palabra_secreta):
        self.__palabra_secreta = None
        if not self.set_palabra_secreta(palabra_secreta):
            raise ValueError("Formato invalido")
        palabra_original = list(self.__palabra_secreta)
        palabra_oculta = ["_"]* len(palabra_original)
        self.__matriz = [palabra_original,palabra_oculta]
        self.__letras_utilizadas = []

    def get_palabra_secreta(self):
        return self.__palabra_secreta

    def set_palabra_secreta(self,palabra_secreta):
        if isinstance(palabra_secreta,str) and len(palabra_secreta.strip()) > 0 and palabra_secreta.strip().isalpha():
            self.__palabra_secreta = palabra_secreta.strip().upper()
            return True
        return False

    def letra_utilizada(self,letra):
        if isinstance(letra,str) and len(letra.strip()) == 1 and letra.strip().isalpha():
            for  let in self.__letras_utilizadas:
                if let == letra.strip().upper():
                    return True

        return False

    def registrar_letra(self,letra):
        if isinstance(letra,str) and len(letra.strip()) == 1 and letra.strip().isalpha() and not self.letra_utilizada(letra):
            self.__letras_utilizadas.append(letra.strip().upper())
            return True
        return False

    def buscar_letra(self,letra):
        if isinstance(letra,str) and len(letra.strip()) == 1 and letra.strip().isalpha():
            encontrada = False
            for columna in range(len(self.__matriz[0])):
                if self.__matriz[0][columna] == letra.strip().upper():
                    self.__matriz[1][columna] = letra.strip().upper()
                    encontrada = True
            return encontrada
        return False

    def palabra_descubierta(self):
        for columna in range(len(self.__matriz[1])):
            if self.__matriz[1][columna] == "_":
                return False
        return True

    def mostrar_matriz(self):
        return self.__matriz

    def obtener_letras_utilizadas(self):
        return self.__letras_utilizadas