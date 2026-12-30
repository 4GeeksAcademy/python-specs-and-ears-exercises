# `003` When Something Goes Wrong

In a demonstration, everything goes well: a person books an appointment and receives the confirmation. The problems appear in the other situations. The clinic is closed, two people want the same time, or a clinic does something that the others don't.

Nobody mentions them at the beginning, so nobody decides them. Three patterns help you to look for them: `state`, `unwanted` and `optional`.

## 📝 Instructions:

Write in `REQUIREMENTS` one requirement for each sentence of the reception:

| | The reception says | Pattern |
| --- | --- | --- |
| `R5` | "At night, people write to us and nobody answers." | `state` |
| `R6` | "We can't give appointments with a vet who is on holiday." | `state` |
| `R7` | "Sometimes two people choose the same time." | `unwanted` |
| `R8` | "Some messages don't arrive, and we don't know it." | `unwanted` |
| `R9` | "Some of our clinics also treat exotic animals." | `optional` |
| `R10` | "Online payment would be nice in the clinics that have it." | `optional` |

1. Begin each one as its pattern says:

   ```text
   While ..., the system shall ...
   If ..., then the system shall ...
   Where ..., the system shall ...
   ```

2. Use `shall` once, and no vague words.

3. In `R7` and `R8`, say what the **person** sees or receives. "The system shall handle the error" doesn't say anything.

## 📎 Expected result:

```text
R5: While
R6: While
R7: If
R8: If
R9: Where
R10: Where
```

## 💡 Hints:

+ In `R5`, imagine that a person writes five messages in one night. Do they receive five answers?

+ In `R7`, what does the second person need so they don't have to call?

+ In Spanish: `Mientras ..., el sistema debe`, `Si ..., entonces el sistema debe` and `Donde ..., el sistema debe`.
