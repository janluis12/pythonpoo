#DECLARACION DE NUESTRA PRIMERA CLASE
class Alumnos():
    #metodo constructor
    def __init__(self, nombre,edad,nota,cuidad):
        self.nombre = nombre
        self.edad = edad
        self.nota = nota
        self.cuidad = cuidad
    
    #metodo para mostrar datos
    def mostrardatosalumnos(self):
        print(self.nombre,self.edad,self.nota,self.cuidad)

#objecto perteneciente a la clase alumno   
alumnos1=Alumnos("janluis", 26,80,"santiago")
alumnos1.mostrardatosalumnos()