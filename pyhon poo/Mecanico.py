class Mecanico:
    
    def __init__(self, nombre, especialidad, experiencia):
        self._nombre = nombre
        self._especialidad = especialidad
        self._experiencia = experiencia
        self._autos_reparados = 0
    
    def get_nombre(self):
        return self._nombre
    
    def set_nombre(self, nombre):
        self._nombre = nombre
    
    def get_especialidad(self):
        return self._especialidad
    
    def set_especialidad(self, especialidad):
        self._especialidad = especialidad
    
    def get_experiencia(self):
        return self._experiencia
    
    def set_experiencia(self, experiencia):
        self._experiencia = experiencia
    
    def get_autos_reparados(self):
        return self._autos_reparados
    
    def diagnosticar(self, auto):
        return f"{self._nombre} revisando {auto.get_marca()} {auto.get_modelo()}"
    
    def reparar(self, auto, pieza):
        self._autos_reparados += 1
        return f"Reparando {pieza} del {auto.get_marca()}"
    
    def cambiar_aceite(self, auto):
        return f"Cambiando aceite del {auto.get_marca()}"
    
    def revisar_frenos(self, auto):
        return f"Revisando frenos del {auto.get_marca()}"
    
    def cambiar_llantas(self, auto):
        return f"Cambiando llantas del {auto.get_marca()}"
    
    def hacer_alineacion(self, auto):
        return f"Haciendo alineación del {auto.get_marca()}"
    
    def mostrar_info(self):
        return f"Nombre: {self._nombre}, Especialidad: {self._especialidad}, Experiencia: {self._experiencia} años, Autos reparados: {self._autos_reparados}"