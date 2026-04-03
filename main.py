# se importa la clase app desde la capa de interfaz
from ui.app_tkinter import App

# este bloque asegura que el programa se ejecute directamente
if __name__ == "__main__":
    
    # crea una instancia de la aplicación
    app = App()
    
    # inicia la interfaz gráfica
    app.run()