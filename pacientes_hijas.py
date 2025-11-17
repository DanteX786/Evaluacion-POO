from paciente_padre import paciente

class paciente_general(paciente):
    def __init__(self, nombre, identificacion, costo_base_servicio, tipo_consulta, descuento_eps):
        super().__init__(nombre, identificacion, costo_base_servicio)
        if not (0 <= descuento_eps <= 1):
            raise ValueError("El descuento EPS debe estar entre 0 y 1 (por ejemplo 0.20 para 20%).")
        self.__tipo_consulta = tipo_consulta
        self.__descuento_eps = descuento_eps
    def calcular_costo_final(self):
        descuento = self.get_costo_base() * self.__descuento_eps
        subtotal = self.get_costo_base() - descuento
        tasa_admin = subtotal * paciente.TASA_ADM_CLINICA
        total = subtotal + tasa_admin
        return total
    def __str__(self):
        return f"{super().__str__()} Tipo: {self.__tipo_consulta}"

class paciente_urgencias(paciente):
    RECARGO_URGENCIAS = 50000
    def __init__(self, nombre, identificacion, costo_base_servicio, prioridad):
        super().__init__(nombre, identificacion, costo_base_servicio)
        self.__prioridad = prioridad
    def calcular_costo_final(self):
        subtotal = self.get_costo_base() + paciente_urgencias.RECARGO_URGENCIAS
        tasa_admin = subtotal * paciente.TASA_ADM_CLINICA
        total = subtotal + tasa_admin
        return total
    def __str__(self):
        return f"{super().__str__()} Urgencia prioridad {self.__prioridad}"

class paciente_uci(paciente):
    #El costo base del dia de la USI sera si o si 800000    
    COSTO_DIA_UCI = 800000
    def __init__(self, nombre, identificacion, costo_base_servicio, dias_hospitalizacion,soporte_vital):
        super().__init__(nombre, identificacion, costo_base_servicio, dias_hospitalizacion)
        if dias_hospitalizacion == 0:
            raise ValueError("Un paciente en UCI debe tener al menos 1 día de hospitalización.")

        self.__soporte_vital = soporte_vital
    def calcular_costo_final(self):
        costo_hosp = self.get_dias() * paciente_uci.COSTO_DIA_UCI
        subtotal = self.get_costo_base() + costo_hosp
        tasa_admin = subtotal * paciente.TASA_ADM_CLINICA
        total = subtotal + tasa_admin
        return total
    def __str__(self):
        return f"{super().__str__()} UCI {'con soporte vital' if self.__soporte_vital else 'sin soporte vital'}"
