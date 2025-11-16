

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

def recomendacion(imc):
    if imc <18.5:
        print("PESO BAJO")
        alimentacion = ["• Aumentar la ingesta calórica de forma saludable.", "• Comer 5-6 veces al día (desayuno, media mañana, almuerzo, merienda, cena, snack nocturno).", "• Incluir alimentos ricos en proteínas: huevos, pescado, carnes magras, legumbres.", "• Añadir grasas saludables: aguacate, frutos secos, aceite de oliva.", "•	Batidos de frutas con avena o leche entera como snack."]
        ejercicio = ["•	Ejercicios de fuerza/resistencia: pesas, ejercicios con peso corporal (flexiones, sentadillas).", "• Evitar cardio intenso; priorizar entrenamientos de fuerza 3-4 veces por semana.", "• Objetivo: aumentar masa muscular."]
        rutina = ["• Despertarse temprano y hacer un desayuno nutritivo", "• Comer cada 3 horas.", "• Realizar una rutina de fuerza por la tarde (45 minutos).", "•	Dormir al menos 8 horas."]
        video = ["https://www.youtube.com/embed/DkMTo_98beo?si=TYd86aqtoAA1SelM"]
        return alimentacion,ejercicio,rutina,video
    
    if imc >=18.5 and imc <24.9:
        alimentacion =["• Dieta balanceada: frutas, verduras, proteínas magras, carbohidratos integrales.", "•	Controlar porciones y evitar excesos de azúcares y grasas.", "•	Mantener buena hidratación (agua > 2L/día)."]
        ejercicio = ["• Mezcla de ejercicio aeróbico (cardio) y fuerza", "• Cardio: 150 min/semana (caminar, correr, bicicleta).", "• Fuerza: 2-3 veces por semana."]
        rutina = ["• Incluir caminatas o ejercicio físico moderado.", "• 3 comidas principales + 2 snacks saludables", "• Dormir entre 7-9 horas."]
        return alimentacion,ejercicio,rutina
      
    if imc >= 25.0 and imc <29.9:
        alimentacion = ["• Reducir calorías: evitar fritos, refrescos, dulces.", "•	Comer más vegetales, proteínas magras (pollo, pescado) y cereales integrales.", "• Evitar comidas procesadas y reducir sal."]
        ejercicio = ["•	Cardio moderado: caminar rápido, trotar suave, bici – al menos 30-45 min diarios.", "• Introducir ejercicios de fuerza 2 veces por semana.", "• Aumentar movimiento durante el día (subir escaleras, caminar más)."]
        rutina = ["• Desayuno saludable alto en fibra.", "•	Ejercicio 5-6 veces por semana.", "• Evitar cenar tarde y controlar porciones.", "•	Hidratación constante."]
        return alimentacion,ejercicio,rutina
      
    if imc >= 30.0 and imc <34.9:
        alimentacion = ["• Plan de alimentación bajo en calorías supervisado por nutricionista.", "• Comer lentamente y ser consciente de las porciones.", "• Eliminar bebidas azucaradas y comida rápida."]
        ejercicio = ["•	Iniciar con caminar 30 minutos al día, aumentar gradualmente.", "•	Ejercicios de bajo impacto (natación, bicicleta estática).", "•	Incorporar fuerza ligera 1-2 veces/semana."]
        rutina = ["• Actividad física diaria adaptada.", "•	Dormir bien (falta de sueño puede aumentar el apetito).", "• Planificar comidas con anticipación.", "•	Evaluación médica y control de presión, glucosa, etc."]
        return alimentacion,ejercicio,rutina
        

#@app.route("/enviar")
#def calcula_imc():



