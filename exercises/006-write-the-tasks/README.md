# `006` Write the Tasks

The reception has approved this requirement:

```text
R1: When a person cancels an appointment, the system shall free its time and send a message to the owner.
```

If you give it to an agent like this, you receive one big change that is difficult to review. If you divide it into tasks, you can check each one before the next one begins.

A good task says three things: which **requirement** it comes from, what has to be **done**, and how you **check** it. This is one from the program of a library:

```python
{
    "requirement": "R0",
    "do": "Write the function that searches for a book by its title",
    "check": "The test test_search_finds_a_book passes",
}
```

## 📝 Instructions:

1. In `TASKS`, write between 3 and 5 tasks for `R1`, with the same three keys.

2. `R1` does two things. Together, the tasks have to free the time **and** send the message.

3. In each `check`, write what somebody runs or looks at, and what they find. "It works" isn't a check.

## 📎 Expected result:

```text
1. Write cancel(appointment), which frees its time
   Check: the test finds that time in the free ones
...
```

## 💡 Hints:

+ Read only the `check` of a task. Could another person do it without asking you anything?

+ What happens if somebody cancels the same appointment twice? It can be a task.
