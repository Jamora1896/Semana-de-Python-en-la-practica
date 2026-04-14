
#print("Semana de python en la práctica")
#print("Clase 1")

# Recibir DATOS del usuario
#Comando input()
#input("Escribe tu la clave: ")
#input("cual es el mejor lenguaje de programación: ")

#ALMACENANDO VARIABLES
'''proyecto = "Mi primer proyecto con python"
Frase1 = "Estoy aprendiendo Python de la forma correcta"
print(proyecto)
print(Frase1)'''

#MEZCLANDO LOS CONCEPTOS 
proyecto = input("Escriba la descripción del proyecto: ")
horas_estimadas = input("Escriba cuantas horas estimas que te tomará el proyecto: ")
valor_hora = input("Escriba el valor por hora que le asignas a tu trabajo: ")
plazo_estimado = input("Escriba cuanto tiempo estima que tomará para entregar el proyecto: ")

'''print(proyecto)
print(horas_estimadas)
print(valor_hora)
print(plazo_estimado)


#CALCULOS CON PYTHON 
print(10+4)
print(10-8)
print(10*4)
print(10/2)'''

valor_total = (int(horas_estimadas)) * int(valor_hora)
#print(valor_total)

#GENERADOR DE PDF'S

#1. CREAR UN PDF 
#2. DEFINIR TIPO DE LETRA 
#3. LLENAR LOS DATOS 
#4. GUARDAR EL ENTREGABLE 

from fpdf import FPDF
pdf = FPDF()

pdf.add_page()
pdf.set_font("Arial")
pdf.image("Template.png.jpeg", 0, 0)
pdf.text(115, 145, proyecto)
pdf.text(115, 160, horas_estimadas)
pdf.text(115, 175, valor_hora)
pdf.text(115, 190, plazo_estimado)
pdf.text(115, 205, str(valor_total))

pdf.output("Presupuesto.pdf")

print("Presupuesto generado con éxito")



