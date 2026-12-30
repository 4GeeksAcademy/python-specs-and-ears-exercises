# `007` The Change

The first version was finished: all the tasks are done. This morning, this message arrived:

> "Two things. The reminder of 24 hours is too late, people have already made other plans. **Let's do it 48 hours before.**
>
> And the cancellations: if there are **less than 24 hours left**, they can't cancel on the page any more. They have to call us, because we need to fill that time. Everything else stays the same."

It's tempting to open the code and change a 24. But then the spec says 24 and the program does 48, and the next agent that reads the spec will "fix" it.

**First the spec. Then the tasks. Then the code.**

## 📝 Instructions:

1. In `SPEC`, change the requirements that are no longer true. Keep their names.

2. Add a requirement `R6` for what a person finds when there are less than 24 hours left.

3. In `TASKS`, write `False` in `done` for the ones that have to be done again, and update their `do` and their `check`. The ones that aren't affected stay as `True`.

4. Check that each requirement has at least one task. You can add new tasks: they begin with `done` as `False`.

## 📎 Expected result:

```text
Requirements: 6
Tasks to do: T3, T5, T6, T8
Tasks that stay: T1, T2, T4, T7
```

You may have other new tasks.

## 💡 Hints:

+ Go through the seven tasks one by one. For each one, say in one sentence why it changes or why it doesn't.

+ `T4` runs each hour. Does it depend on how many hours before the reminder is sent?

+ `T8` isn't obligatory, but think about it: on the day of the change, somebody has an appointment in 30 hours. Will they receive a reminder?
