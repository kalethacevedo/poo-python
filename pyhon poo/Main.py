from Auto import Auto
from Mecanico import Mecanico
from Maquina import Maquina

print("--- REGISTRAR AUTO ---")
marca = input("Marca: ")
modelo = input("Modelo: ")
año = int(input("Año: "))
color = input("Color: ")

auto1 = Auto(marca, modelo, año, color)

print("\n--- REGISTRAR MECANICO ---")
nombre = input("Nombre: ")
especialidad = input("Especialidad: ")
experiencia = int(input("Años de experiencia: "))

mecanico1 = Mecanico(nombre, especialidad, experiencia)

print("\n--- REGISTRAR MAQUINA ---")
tipo = input("Tipo: ")
modelo_maq = input("Modelo: ")
capacidad = input("Capacidad: ")

maquina1 = Maquina(tipo, modelo_maq, capacidad)

print("\n--- AUTO ---")
print(auto1.mostrar_info())
print(auto1.arrancar())
print(auto1.acelerar(50))
print(auto1.tocar_bocina())
print(auto1.frenar(20))


print(f"Marca: {auto1.get_marca()}")
print(f"Velocidad: {auto1.get_velocidad()} km/h")


nuevo_color = input("\nNuevo color para el auto: ")
auto1.set_color(nuevo_color)
print(f"Color actualizado: {auto1.get_color()}")

print("\nMECANICO ")
print(mecanico1.mostrar_info())
print(mecanico1.diagnosticar(auto1))
print(mecanico1.reparar(auto1, "motor"))
print(mecanico1.cambiar_aceite(auto1))
print(mecanico1.revisar_frenos(auto1))
print(f"Autos reparados: {mecanico1.get_autos_reparados()}")

print("\nMAQUINA")
print(maquina1.mostrar_info())
print(maquina1.activar())
print(maquina1.soldar("chasis"))
print(maquina1.pintar(auto1))
print(maquina1.pulir(auto1))
print(maquina1.ensamblar("motor"))
print(maquina1.mostrar_info())