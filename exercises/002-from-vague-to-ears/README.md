# `002` From Vague to EARS

Look at how one sentence changes, in the program of a library:

> "The library should answer fast."

```text
When a person searches for a book, the system shall show the results in 2 seconds or less.
```

The second one says **when** it happens, **who** does it, **what** the system does and **how much** is enough. The number wasn't in the sentence. Somebody had to decide it.

## 📝 Instructions:

Write in `REQUIREMENTS` one requirement for each sentence of the reception:

| | The reception says | Pattern |
| --- | --- | --- |
| `R1` | "Each appointment needs its data." | `always` |
| `R2` | "The data of the people is private." | `always` |
| `R3` | "The confirmation should arrive fast." | `event` |
| `R4` | "Tell people before their appointment, because they forget it." | `event` |

1. Begin each one as its pattern says. `always` begins with `The system shall`, and `event`, with `When ..., the system shall`.

2. Write `shall` **once** in each requirement. If you need two, there are two requirements.

3. Decide what is missing. `R1` says which data. `R2` says who can see what. `R3` and `R4` need a number.

4. Don't use vague words, such as "fast", "easy" or "correctly".

## 📎 Expected result:

```text
R1: 16 words
R2: 19 words
R3: 17 words
R4: 18 words
```

Your numbers will be different.

## 💡 Hints:

+ Imagine that somebody shows you the finished program. What would you look at to say "yes, it does it"?

+ In real life you would ask Abril for the number. Here you can choose it, but you have to be able to defend it.

+ In Spanish: `El sistema debe...` and `Cuando ..., el sistema debe...`
