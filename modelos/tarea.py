
class Tarea:
    def __init__(self, id, descripcion):
        # identificador único de la tarea
        self.id = id
        
        # el texto que describe la tarea
        self.descripcion = descripcion
        
        # estado de la tarea: False = pendiente y True = completada
        self.completada = False

    def marcar_completada(self):
        # Cambia el estado de la tarea a completada
        self.completada = True