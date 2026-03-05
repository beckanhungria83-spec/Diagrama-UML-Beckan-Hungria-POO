class Contrato:
    def __init__(self, tipo, salario):
        self.__tipo = tipo
        self.__salario = salario

    def mostrar_contrato(self):
        return f"Tipo: {self.__tipo}, Salario: {self.__salario}"

    def get_salario(self):
        return self.__salario


class Empleado:
    def __init__(self, nombre, id_empleado, contrato):
        self.__nombre = nombre
        self.__id = id_empleado
        self.__contrato = contrato

    def mostrar_info(self):
        return f"Empleado: {self.__nombre} - ID: {self.__id}"

    def calcular_salario(self):
        return self.__contrato.get_salario()


class Administrativo(Empleado):

    def calcular_salario(self):
        salario = super().calcular_salario()
        return salario + 200  # bono administrativo


class Operativo(Empleado):

    def calcular_salario(self):
        salario = super().calcular_salario()
        return salario + 100  # bono operativo


class Departamento:
    def __init__(self, nombre):
        self.__nombre = nombre
        self.__empleados = []

    def agregar_empleado(self, empleado):
        self.__empleados.append(empleado)

    def mostrar_empleados(self):
        for e in self.__empleados:
            print(e.mostrar_info(), "Salario:", e.calcular_salario())


class Empresa:
    def __init__(self, nombre):
        self.__nombre = nombre
        self.__departamentos = []

    def agregar_departamento(self, departamento):
        self.__departamentos.append(departamento)

    def mostrar_departamentos(self):
        for d in self.__departamentos:
            print("Departamento:", d._Departamento__nombre)
            d.mostrar_empleados()


# Programa principal
contrato1 = Contrato("Indefinido", 1500)
contrato2 = Contrato("Temporal", 1200)

emp1 = Administrativo("Ana", 1, contrato1)
emp2 = Operativo("Luis", 2, contrato2)

dep = Departamento("Recursos Humanos")
dep.agregar_empleado(emp1)
dep.agregar_empleado(emp2)

empresa = Empresa("TechCorp")
empresa.agregar_departamento(dep)

empresa.mostrar_departamentos()