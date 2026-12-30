# `001` ¿Qué patrón?

Antes de escribir un requisito, decides qué tipo de situación describe. Hazte estas preguntas en orden y quédate con el primer "sí":

1. ¿Solo lo tienen algunas clínicas? → `optional`
2. ¿Es algo que nadie quiere que pase? → `unwanted`
3. ¿Dura un tiempo? → `state`
4. ¿Pasa en un momento? → `event`
5. Ninguna de las anteriores → `always`

## 📝 Instrucciones:

1. Lee las 10 frases de `SENTENCES`. Las dijo la recepción de Lince.

2. En `PATTERNS`, escribe el patrón de cada una: `"always"`, `"event"`, `"state"`, `"unwanted"` u `"optional"`. Hay dos de cada uno.

## 📎 Resultado esperado:

```text
always: 2
event: 2
state: 2
unwanted: 2
optional: 2
```

## 💡 Pistas:

+ `event` y `state` se confunden con facilidad. "La clínica cierra" es un momento. "La clínica está cerrada" dura toda la noche.

+ El patrón no depende de las palabras de la persona. Un "a veces" puede esconder algo que sale mal.
