class Alumno:
    def __init__(self, dni, nombres, apellidos, ciclo, telefono="", direccion="", id_programa=None):
        self.dni=dni; self.nombres=nombres; self.apellidos=apellidos; self.ciclo=ciclo
        self.telefono=telefono; self.direccion=direccion; self.id_programa=id_programa
    def to_dict(self):
        return {"dni":self.dni,"nombres":self.nombres,"apellidos":self.apellidos,"ciclo":self.ciclo,
                "telefono":self.telefono,"direccion":self.direccion,"id_programa":self.id_programa}

class Curso:
    def __init__(self, nombre, ciclo, creditos, horas, id_programa):
        self.nombre=nombre; self.ciclo=ciclo; self.creditos=creditos; self.horas=horas; self.id_programa=id_programa
    def to_dict(self):
        return {"nombre":self.nombre,"ciclo":self.ciclo,"creditos":self.creditos,"horas":self.horas,"id_programa":self.id_programa}
