# `006` Escribe las tareas

La recepción ha aprobado este requisito:

```text
R1: Cuando una persona cancela una cita, el sistema debe liberar su hora y enviarle un mensaje.
```

Si se lo das así a un agente, recibes un solo cambio grande y difícil de revisar. Si lo divides en tareas, puedes comprobar cada una antes de que empiece la siguiente.

Una buena tarea dice tres cosas: de qué **requisito** sale, qué hay que **hacer** y cómo se **comprueba**. Esta es del programa de una biblioteca:

```python
{
    "requirement": "R0",
    "do": "Escribir la función que busca un libro por su título",
    "check": "El test test_search_finds_a_book pasa",
}
```

## 📝 Instrucciones:

1. En `TASKS`, escribe entre 3 y 5 tareas para `R1`, con las mismas tres claves.

2. `R1` hace dos cosas. Entre todas, las tareas tienen que liberar la hora **y** enviar el mensaje.

3. En cada `check`, escribe qué ejecuta o qué mira alguien, y qué encuentra. "Funciona" no es una comprobación.

## 📎 Resultado esperado:

```text
1. Escribir cancel(appointment), que libera su hora
   Check: el test encuentra esa hora entre las libres
...
```

## 💡 Pistas:

+ Lee solo el `check` de una tarea. ¿Podría hacerlo otra persona sin preguntarte nada?

+ ¿Qué pasa si alguien cancela dos veces la misma cita? Puede ser una tarea.
