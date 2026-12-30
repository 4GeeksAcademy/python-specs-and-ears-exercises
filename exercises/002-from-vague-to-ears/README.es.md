# `002` De vago a EARS

Mira cómo cambia una frase, en el programa de una biblioteca:

> "La biblioteca debería responder rápido."

```text
Cuando una persona busca un libro, el sistema debe mostrar los resultados en 2 segundos o menos.
```

La segunda dice **cuándo** pasa, **quién** lo hace, **qué** hace el sistema y **cuánto** es suficiente. El número no estaba en la frase. Alguien tuvo que decidirlo.

## 📝 Instrucciones:

Escribe en `REQUIREMENTS` un requisito para cada frase de la recepción:

| | La recepción dice | Patrón |
| --- | --- | --- |
| `R1` | "Cada cita necesita sus datos." | `always` |
| `R2` | "Los datos de las personas son privados." | `always` |
| `R3` | "La confirmación debería llegar rápido." | `event` |
| `R4` | "Avisad a la gente antes de su cita, que se le olvida." | `event` |

1. Empieza cada uno como dice su patrón. `always` empieza por `El sistema debe`, y `event`, por `Cuando ..., el sistema debe`.

2. Escribe `debe` **una vez** en cada requisito. Si necesitas dos, son dos requisitos.

3. Decide lo que falta. `R1` dice qué datos. `R2` dice quién puede ver qué. `R3` y `R4` necesitan un número.

4. No uses palabras vagas, como "rápido", "fácil" o "correctamente".

## 📎 Resultado esperado:

```text
R1: 16 words
R2: 19 words
R3: 17 words
R4: 18 words
```

Tus números serán distintos.

## 💡 Pistas:

+ Imagina que alguien te enseña el programa terminado. ¿Qué mirarías para decir "sí, lo hace"?

+ En la vida real, le preguntarías el número a Abril. Aquí puedes elegirlo, pero tienes que poder defenderlo.

+ En inglés: `The system shall...` y `When ..., the system shall...`
