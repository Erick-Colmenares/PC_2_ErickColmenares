#Calculo del Salario Mensual
#EACV
salarios = 500
dias = 22

#Salario Bruto
#EACV
salario_bruto = salarios * dias

#Descuentos
#EACV
descuento_seguro = salario_bruto * 0.10
descuento_ahorro = salario_bruto * 0.05

#Salario Neto
#EACV
salario_neto = salario_bruto - (descuento_seguro + descuento_ahorro)

#Mostrar valores
#EACV
print("Salario Bruto: ", salario_bruto)
print("Descuento por Seguro: ", descuento_seguro)
print("Descuento por Ahorro: ", descuento_ahorro)
print("Salario Neto: ", salario_neto)