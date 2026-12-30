# `000` Welcome to Specs and EARS

We are very excited to have you here! 🎉

**Lince** is a group of small veterinary clinics. Its reception receives 80 calls a day, and an agent is going to build a program to book appointments. Abril, from the reception, wrote what they need:

> "The confirmation should arrive fast. And tell people before their appointment, because they forget it."

The agent did exactly that. The confirmation arrived in 4 minutes, and the reminder, ten minutes before the appointment. Was it wrong? Nobody can say it: "fast" and "before" don't have a number.

When something is missing, an agent often **decides for you**, and you find out when it's already done. Here you'll practice how to decide it first, in writing.

| | Requirement | Can you check it? |
| --- | --- | --- |
| ❌ | The confirmation should arrive fast | No. For whom? How fast? |
| ✅ | When a person books an appointment, the system shall send a confirmation in 1 minute or less | Yes. With a clock |

## The five patterns

The second one is written in **EARS**, a way to write requirements with five patterns. You'll use this table in several exercises:

| Pattern | When you use it | How it begins |
| ------- | --------------- | ------------- |
| `always` | It's always true | **The** system **shall**... |
| `event` | Something happens | **When** ..., the system **shall**... |
| `state` | While something is true | **While** ..., the system **shall**... |
| `unwanted` | Something goes wrong | **If** ..., **then** the system **shall**... |
| `optional` | Only some places have it | **Where** ..., the system **shall**... |

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001-003` | Choose a pattern, and turn vague sentences into requirements |
| `004` | Decide what stays out of the first version |
| `005-006` | Tell a spec from a plan and a task, and write tasks that can be checked |
| `007` | Change the spec first, and then the tasks |
| `008` | Choose how to begin: with a spec, a goal or a number |

## How to work on each exercise

1. Read the instructions and look at the expected result.
2. Write your answer in `app.py`.
3. Click **Run** to execute it.
4. Click **Test** and iterate until every test passes.

You don't need a key or the Internet. When an exercise asks you for a text, you can write it in English or in Spanish: the tests also understand `Cuando ..., el sistema debe`.

The tests check the form. They know if a requirement begins with `When`, but not if the idea is good. The solution shows one good answer, not the only one.

Write your answer first. Then you can ask the agent for questions, but not for the solution. For example: `You're going to build this spec. Which questions would you have to ask me? Don't rewrite anything.`

Click **Next →** in the top right corner when you are ready.
