from abc import ABC, abstractmethod

class paciente(ABC):
    # Conatasnte del 5% de tasa administrativa, se define ya como variable fija en padre porque se uasara igual para todas las clases hijas
    TASA_ADM_CLINICA = 0.05 
    def __init__(self, nombre, identificacion, costo_base_servicio, dias_hospitalizacion=0): #la hospitalizacion se inicia en 0
        #aca le condicionamos a que los valores sean el tipo de dato que debe ingresar, 
        #por ejemlo que sea texto o mayor a 0 o u numero en vez de un string
        if not isinstance(nombre, str): 
            raise ValueError("El nombre debe ser texto.")
        if not isinstance(identificacion, str):
            raise ValueError("La identificación debe ser numérica.")
        try:
            costo_base_servicio = float(costo_base_servicio)
            if costo_base_servicio <= 0:
                raise ValueError("El costo base debe ser un valor positivo.")
        except ValueError:
            raise ValueError("El costo base debe ser un número válido.")
        try:
            dias_hospitalizacion = int(dias_hospitalizacion)
            if dias_hospitalizacion < 0:
                raise ValueError("Los días de hospitalización no pueden ser negativos.")
        except ValueError:
            raise ValueError("Los días de hospitalización deben ser un número entero.")
        self.__nombre = nombre
        self.__identificacion = identificacion
        self.__costo_base_servicio = costo_base_servicio
        self._dias_hospitalizacion = dias_hospitalizacion
    #los getters para los atributos privados, para poder usarlos en las clases hijas
    def get_nombre(self):
        return self.__nombre

    def get_identificacion(self):
        return self.__identificacion

    def get_costo_base(self):
        return self.__costo_base_servicio

    def get_dias(self):
        return self._dias_hospitalizacion
    #este metodo se deja en pass porque las clases hijas lo van a sobreescribir
    
    @abstractmethod
    def calcular_costo_final(self):
        pass
    def __str__(self):
        return f"Paciente: {self.__nombre} C.C: {self.__identificacion}"

    