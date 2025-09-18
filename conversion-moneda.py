    # Paso 1: Definir el valor actual del Euro y Dolar respecto del Peso Mexicano

TC_eur_a_mex = 23.70
TC_usd_mex = 20.75


    # Paso 2: Solicitar al usuario el tipo de conversión (Euro a Mex o Dolar a Mex)
tipo_conversion = input("Ingrese la moneda de origen para la conversión (EUR/USD): ")


    # Paso 3: Solicitar al usuario el monto a convertir

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

    # Paso 4: Realizar la conversión utilizando el TC correspondiente

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * TC_eur_a_mex
    print("El resultado de la conversion de EUR a MEX es: ", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * TC_usd_mex
    print("El resultado de la conversion de USD a MEX es: ", resultado)
else:
    print("No está disponible este tipo de conversion actualmente")
    
