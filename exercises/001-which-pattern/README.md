# `001` Which Pattern?

Before you write a requirement, you decide what type of situation it describes. Ask yourself these questions in order, and stop at the first "yes":

1. Do only some clinics have it? → `optional`
2. Is it something that nobody wants to happen? → `unwanted`
3. Does it last for a while? → `state`
4. Does it happen in one moment? → `event`
5. None of them → `always`

## 📝 Instructions:

1. Read the 10 sentences in `SENTENCES`. The reception of Lince said them.

2. In `PATTERNS`, write the pattern of each one: `"always"`, `"event"`, `"state"`, `"unwanted"` or `"optional"`. There are two of each.

## 📎 Expected result:

```text
always: 2
event: 2
state: 2
unwanted: 2
optional: 2
```

## 💡 Hints:

+ `event` and `state` are easy to confuse. "The clinic closes" is a moment. "The clinic is closed" lasts all night.

+ The pattern doesn't depend on the words of the person. "Sometimes" can hide something that goes wrong.
