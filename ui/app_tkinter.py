
import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio

class App:
    def __init__(self):
        self.servicio = TareaServicio()


        # configuración de la ventana 
        self.root = tk.Tk()
        self.root.title("Lista de Tareas")
        self.root.geometry("420x520")
        self.root.configure(bg="#ffd6e7")

        # permite capturar eventos de teclado
        self.root.focus_set()

        # título 
        self.label = tk.Label(
            self.root,
            text="Lista de Tareas",
            font=("Segoe UI", 18, "bold"),
            bg="#ffd6e7"
        )
        self.label.pack(pady=10)

        # campo de entrada
        self.entry = tk.Entry(self.root, width=30)
        self.entry.pack(pady=10)

        # enter solo aquí para agregar tarea y evitar conflictos con otros atajos
        self.entry.bind("<Return>", self.agregar_tarea_evento)

    
        # c = completa una tarea
        self.root.bind_all("<c>", self.completar_tarea_evento)
        self.root.bind_all("<C>", self.completar_tarea_evento)

        # d = elimina una tarea
        self.root.bind_all("<D>", self.eliminar_tarea_evento)
        self.root.bind_all("<d>", self.eliminar_tarea_evento)


        # escape para cerrar la aplicación
        self.root.bind_all("<Escape>", self.cerrar_aplicacion)

        # botones
        tk.Button(self.root, text="Añadir", command=self.agregar_tarea).pack(pady=5)
        tk.Button(self.root, text="Completar", command=self.completar_tarea).pack(pady=5)
        tk.Button(self.root, text="Eliminar", command=self.eliminar_tarea).pack(pady=5)


        # lista de tareas
        self.listbox = tk.Listbox(self.root, width=40, height=15)
        self.listbox.pack(pady=10)

        # doble clic para completar tarea
        self.listbox.bind("<Double-1>", self.completar_tarea_evento)

    def run(self):
        self.root.mainloop()

    # actualiza la lista
    def refrescar_lista(self):
        self.listbox.delete(0, tk.END)

        for tarea in self.servicio.listar_tareas():
            texto = tarea.descripcion

            if tarea.completada:
                texto = "[Hecho] " + texto
                self.listbox.insert(tk.END, f"{tarea.id} - {texto}")
                self.listbox.itemconfig(tk.END, fg="gray")
            else:
                self.listbox.insert(tk.END, f"{tarea.id} - {texto}")


    # agrega una tarea
    def agregar_tarea(self):
        descripcion = self.entry.get()

        if descripcion.strip() == "":
            messagebox.showwarning("Aviso", "Ingrese una tarea")
            return

        self.servicio.agregar_tarea(descripcion)
        self.entry.delete(0, tk.END)
        self.refrescar_lista()

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    # obtener id de tarea seleccionada
    def obtener_id(self):
        seleccion = self.listbox.curselection()

        if not seleccion:
            return None

        texto = self.listbox.get(seleccion[0])
        return int(texto.split(" - ")[0])

    # completar tarea 
    def completar_tarea(self):
        id_tarea = self.obtener_id()

        if id_tarea is None:
            messagebox.showwarning("Aviso", "Seleccione una tarea")
            return

        self.servicio.completar_tarea(id_tarea)
        self.refrescar_lista()

    def completar_tarea_evento(self, event):
        self.completar_tarea()


    # eliminar tarea
    def eliminar_tarea(self):
        id_tarea = self.obtener_id()

        if id_tarea is None:
            messagebox.showwarning("Aviso", "Seleccione una tarea")
            return

        self.servicio.eliminar_tarea(id_tarea)
        self.refrescar_lista()

    def eliminar_tarea_evento(self, event):
        self.eliminar_tarea()

    
    # cerrar aplicación
    def cerrar_aplicacion(self, event):
        self.root.destroy()