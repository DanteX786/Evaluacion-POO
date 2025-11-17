class sistema_clinica:
    def __init__(self):
        self.lista_pacientes = []

    def agregar_paciente(self, paciente):
        self.lista_pacientes.append(paciente)

    def generar_reporte_costos(self):
        total_facturacion = 0
        total_tasa_admin = 0
        #Generar reporte de costos de todos los pacientes en la lista
        for p in self.lista_pacientes:
            costo = p.calcular_costo_final()
            tasa = costo / 0.05
            total_facturacion += costo
            total_tasa_admin += tasa
            print(f"{p} - costo final: ${costo:,.0f}")

        print(f"Total facturacion clinica: ${total_facturacion:,.0f}")
        print(f"Total ingresos por tasa administrativa(5%): ${total_tasa_admin:,.0f}")
