# `003` Cuando algo sale mal

En una demostración, todo va bien: una persona reserva una cita y recibe la confirmación. Los problemas aparecen en las demás situaciones. La clínica está cerrada, dos personas quieren la misma hora o una clínica hace algo que las otras no.

Nadie las menciona al principio, así que nadie las decide. Tres patrones te ayudan a buscarlas: `state`, `unwanted` y `optional`.

## 📝 Instrucciones:

Escribe en `REQUIREMENTS` un requisito para cada frase de la recepción:

| | La recepción dice | Patrón |
| --- | --- | --- |
| `R5` | "Por la noche nos escriben y nadie responde." | `state` |
| `R6` | "No podemos dar citas con alguien del equipo veterinario que está de vacaciones." | `state` |
| `R7` | "A veces dos personas eligen la misma hora." | `unwanted` |
| `R8` | "Algunos mensajes no llegan, y no nos enteramos." | `unwanted` |
| `R9` | "Algunas de nuestras clínicas también tratan animales exóticos." | `optional` |
| `R10` | "El pago en línea estaría bien en las clínicas que lo tienen." | `optional` |

1. Empieza cada uno como dice su patrón:

   ```text
   Mientras ..., el sistema debe ...
   Si ..., entonces el sistema debe ...
   Donde ..., el sistema debe ...
   ```

2. Usa `debe` una vez y ninguna palabra vaga.

3. En `R7` y `R8`, di qué ve o qué recibe la **persona**. "El sistema debe gestionar el error" no dice nada.

## 📎 Resultado esperado:

```text
R5: Mientras
R6: Mientras
R7: Si
R8: Si
R9: Donde
R10: Donde
```

## 💡 Pistas:

+ En `R5`, imagina que una persona escribe cinco mensajes en una noche. ¿Recibe cinco respuestas?

+ En `R7`, ¿qué necesita la segunda persona para no tener que llamar?

+ En inglés: `While ..., the system shall`, `If ..., then the system shall` y `Where ..., the system shall`.
