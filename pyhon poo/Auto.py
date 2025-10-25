class Auto:
    
    def __init__(self, marca, modelo, año, color):
        self._marca = marca
        self._modelo = modelo
        self._año = año
        self._color = color
        self._encendido = False
        self._velocidad = 0
    
    def get_marca(self):
        return self._marca
    
    def set_marca(self, marca):
        self._marca = marca
    
    def get_modelo(self):
        return self._modelo
    
    def set_modelo(self, modelo):
        self._modelo = modelo
    
    def get_año(self):
        return self._año
    
    def set_año(self, año):
        self._año = año
    
    def get_color(self):
        return self._color
    
    def set_color(self, color):
        self._color = color
    
    def get_velocidad(self):
        return self._velocidad
    
    def set_velocidad(self, velocidad):
        self._velocidad = velocidad
    
    def arrancar(self):
        self._encendido = True
        return "Auto arrancado"
    
    def apagar(self):
        self._encendido = False
        return "Auto apagado"
    
    def acelerar(self, cantidad):
        self._velocidad += cantidad
        return f"Velocidad: {self._velocidad} km/h"
    
    def frenar(self, cantidad):
        self._velocidad -= cantidad
        return f"Velocidad: {self._velocidad} km/h"
    
    def tocar_bocina(self):
        return "Beep beep"
    
    def mostrar_info(self):
        return f"Marca: {self._marca}, Modelo: {self._modelo}, Año: {self._año}, Color: {self._color}, Velocidad: {self._velocidad} km/h"