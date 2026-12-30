# `000` Te damos la bienvenida a Specs y EARS

¡Nos entusiasma mucho tenerte aquí! 🎉

**Lince** es un grupo de pequeñas clínicas veterinarias. Su recepción recibe 80 llamadas al día, y un agente va a construir un programa para reservar citas. Abril, de la recepción, escribió lo que necesitan:

> "La confirmación debería llegar rápido. Y avisad a la gente antes de su cita, que se le olvida."

El agente hizo exactamente eso. La confirmación llegó en 4 minutos, y el recordatorio, diez minutos antes de la cita. ¿Estaba mal? Nadie puede decirlo: "rápido" y "antes" no tienen un número.

Cuando falta algo, un agente a menudo **decide por ti**, y te enteras cuando ya está hecho. Aquí vas a practicar cómo decidirlo antes, por escrito.

| | Requisito | ¿Puedes comprobarlo? |
| --- | --- | --- |
| ❌ | La confirmación debería llegar rápido | No. ¿Para quién? ¿Cuánto es rápido? |
| ✅ | Cuando una persona reserva una cita, el sistema debe enviar una confirmación en 1 minuto o menos | Sí. Con un reloj |

## Los cinco patrones

El segundo está escrito en **EARS**, una forma de escribir requisitos con cinco patrones. Usarás esta tabla en varios ejercicios:

| Patrón | Cuándo se usa | Cómo empieza |
| ------ | ------------- | ------------ |
| `always` | Es verdad siempre | **El** sistema **debe**... |
| `event` | Pasa algo | **Cuando** ..., el sistema **debe**... |
| `state` | Mientras algo es verdad | **Mientras** ..., el sistema **debe**... |
| `unwanted` | Algo sale mal | **Si** ..., **entonces** el sistema **debe**... |
| `optional` | Solo algunos sitios lo tienen | **Donde** ..., el sistema **debe**... |

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001-003` | Elegir un patrón y convertir frases vagas en requisitos |
| `004` | Decidir qué queda fuera de la primera versión |
| `005-006` | Distinguir una spec de un plan y de una tarea, y escribir tareas comprobables |
| `007` | Cambiar primero la spec y después las tareas |
| `008` | Elegir cómo empezar: con una spec, un objetivo o un número |

## Cómo trabajar cada ejercicio

1. Lee las instrucciones y mira el resultado esperado.
2. Escribe tu respuesta en `app.py`.
3. Haz clic en **Run** para ejecutarlo.
4. Haz clic en **Test** y repite hasta que pasen todos los tests.

No necesitas clave ni Internet. Cuando un ejercicio te pide un texto, puedes escribirlo en español o en inglés: los tests también entienden `Cuando ..., el sistema debe`.

Los tests comprueban la forma. Saben si un requisito empieza por `Cuando`, pero no si la idea es buena. La solución muestra una buena respuesta, no la única.

Escribe primero tu respuesta. Después puedes pedirle preguntas al agente, pero no la solución. Por ejemplo: `Vas a construir esta spec. ¿Qué preguntas tendrías que hacerme? No reescribas nada.`

Haz clic en **Next →** en la esquina superior derecha cuando quieras empezar.
