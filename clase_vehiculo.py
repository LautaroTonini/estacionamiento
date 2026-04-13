class vehiculo:
    def __init__ (self, modelo, marca, puertas, color, patente, combustible):
        self.modelo = modelo
        self.marca = marca
        self.puertas = puertas
        self.color = color
        self.patente = patente
        self.combustible = combustible

def caracteristicas(self):
        print(f"mis caracteristicas son modelo: {self.modelo}, marca: {self.marca}, cantidad de puertas: {self.puertas}, color: {self.color}, patente: {self.patente}, tipo de combustible: {self.combustible}")

class camioneta(vehiculo):
    def __init__(self, modelo, marca, puertas, color, patente, combustible):
        super().__init__(modelo, marca, puertas, color, patente, combustible)


camioneta_1 = camioneta("2007", "toiota", 2, "azulpatito", "aa942op", "electrones")

print(caracteristicas(camioneta_1))


#Grafico uml de clases de la mision artemis 2 ("2 puntos") pal miercoles

#Clases de estacionamiento ya armado

