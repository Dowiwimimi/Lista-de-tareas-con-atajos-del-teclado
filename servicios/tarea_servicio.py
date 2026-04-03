# Se importa el modelo Tarea
from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        # es la lista donde se almacenan todas las tareas
        self.tareas = []
        
        # contador para generar IDs únicos automáticamente
        self.contador_id = 1

    def agregar_tarea(self, descripcion):
        # Se crea una nueva tarea con el ID actual
        tarea = Tarea(self.contador_id, descripcion)
        
        # se agrega la tarea a la lista
        self.tareas.append(tarea)
        
        # se incrementa el contador para la siguiente tarea
        self.contador_id += 1
        
        return tarea

    def listar_tareas(self):
        # retorna todas las tareas registradas
        return self.tareas

    def completar_tarea(self, id):
        # recorre la lista buscando la tarea con el ID indicado
        for tarea in self.tareas:
            if tarea.id == id:
                # marca la tarea como completada
                tarea.marcar_completada()
                return tarea
        
        # si no se encuentra, retorna None
        return None

    def eliminar_tarea(self, id):
        #se filtra la lista eliminando la tarea con el ID indicado
        self.tareas = [tarea for tarea in self.tareas if tarea.id != id]