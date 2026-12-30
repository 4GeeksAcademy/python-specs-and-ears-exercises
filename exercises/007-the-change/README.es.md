# `007` El cambio

La primera versión estaba terminada: todas las tareas están hechas. Esta mañana llegó este mensaje:

> "Dos cosas. El recordatorio de 24 horas llega tarde, la gente ya ha hecho otros planes. **Que sea 48 horas antes.**
>
> Y las cancelaciones: si quedan **menos de 24 horas**, ya no se puede cancelar en la página. Tienen que llamarnos, porque necesitamos ocupar esa hora. Todo lo demás sigue igual."

Dan ganas de abrir el código y cambiar un 24. Pero entonces la spec dice 24 y el programa hace 48, y el próximo agente que lea la spec lo "arreglará".

**Primero la spec. Después las tareas. Después el código.**

## 📝 Instrucciones:

1. En `SPEC`, cambia los requisitos que ya no son verdad. Conserva sus nombres.

2. Añade un requisito `R6` para lo que encuentra una persona cuando quedan menos de 24 horas.

3. En `TASKS`, escribe `False` en `done` para las que hay que hacer otra vez, y actualiza su `do` y su `check`. Las que no se ven afectadas siguen con `True`.

4. Comprueba que cada requisito tiene al menos una tarea. Puedes añadir tareas nuevas: empiezan con `done` en `False`.

## 📎 Resultado esperado:

```text
Requirements: 6
Tasks to do: T3, T5, T6, T8
Tasks that stay: T1, T2, T4, T7
```

Puedes tener otras tareas nuevas.

## 💡 Pistas:

+ Recorre las siete tareas una a una. Para cada una, di en una frase por qué cambia o por qué no.

+ `T4` se ejecuta cada hora. ¿Depende de cuántas horas antes se envía el recordatorio?

+ `T8` no es obligatoria, pero piénsalo: el día del cambio, alguien tiene una cita dentro de 30 horas. ¿Recibirá un recordatorio?
