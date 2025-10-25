class Maquina:
    
    def __init__(self, tipo, modelo, capacidad):
        self._tipo = tipo
        self._modelo = modelo
        self._capacidad = capacidad
        self._activa = False
    
    def get_tipo(self):
        return self._tipo
    
    def set_tipo(self, tipo):
        self._tipo = tipo
    
    def get_modelo(self):
        return self._modelo
    
    def set_modelo(self, modelo):
        self._modelo = modelo
    
    def get_capacidad(self):
        return self._capacidad
    
    def set_capacidad(self, capacidad):
        self._capacidad = capacidad
    
    def activar(self):
        self._activa = True
        return "Maquina activada"
    
    def desactivar(self):
        self._activa = False
        return "Maquina desactivada"
    
    def soldar(self, pieza):
        return f"Soldando {pieza}"
    
    def pintar(self, auto):
        return f"Pintando {auto.get_marca()} de color {auto.get_color()}"
    
    def pulir(self, auto):
        return f"Puliendo {auto.get_marca()}"
    
    def ensamblar(self, componente):
        return f"Ensamblando {componente}"
    
    def mostrar_info(self):
        return f"Tipo: {self._tipo}, Modelo: {self._modelo}, Capacidad: {self._capacidad}"