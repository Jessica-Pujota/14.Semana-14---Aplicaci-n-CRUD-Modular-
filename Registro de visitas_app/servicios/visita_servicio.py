from modelos.visitantes import Visitantes

class VisitaServicio:
    def __init__(self): # Lista privada para encapsular los datos
        self.__visitantes = []

    def registrar_visitante(self, cedula, nombre, motivo): 
        nuevo_visitante = Visitantes(cedula, nombre, motivo)
        self.__visitantes.append(nuevo_visitante)
        return True

    def obtener_todos(self):
        return self.__visitantes

    def eliminar_visitante(self, cedula):
        for v in self.__visitantes:
            if v.cedula == cedula:
                self.__visitantes.remove(v)
                return True
        return False
    