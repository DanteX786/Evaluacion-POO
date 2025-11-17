from pacientes_hijas import paciente_general
from pacientes_hijas import paciente_urgencias
from pacientes_hijas import paciente_uci
from sistema_clinica import sistema_clinica
#Crear instancia del sistema de clinica para imprimir el reporte de costos con los pacientes
sistema = sistema_clinica()

p1 = paciente_general("Juan Camilo valle Calle", "1025760798", 150000, "medicina general", 0.20)
p2 = paciente_urgencias("Axebiel Arias arboleda", "1067750796", 150000, 2)
p3 = paciente_uci("Jario Perez Muñoz", "1035960797", 150000, 3, True)

print(f"paciente 1: {p1}")
print(f"paciente 2: {p2}")
print(f"paciente 3: {p3}")
print("")
sistema.agregar_paciente(p1)
sistema.agregar_paciente(p2)
sistema.agregar_paciente(p3)
print("")
sistema.generar_reporte_costos()
