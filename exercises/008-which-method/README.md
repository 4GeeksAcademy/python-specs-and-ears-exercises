# `008` Which Method?

You don't always begin with a spec. It depends on what you already know:

| Method | You begin with... | It's finished when... |
| --- | --- | --- |
| **SDD**, guided by a spec | A description of the behavior that you want | The behavior is the one of the spec |
| **GDD**, guided by a goal | Something that already says if it's right or not, such as tests that can't change | The tests are green |
| **ODD**, guided by an outcome | A number that you want to improve, without knowing how | The number reaches the target, or you decide to stop |

SDD is a name that you'll find in many places. GDD and ODD don't have one single definition: here we use the one of this table.

## 📝 Instructions:

1. Read the six situations in `SITUATIONS`.

2. In `METHODS`, write how you would begin (`"SDD"`, `"GDD"` or `"ODD"`) and the reason. In a real project they are mixed, so the reason is worth more than the name.

## 📎 Expected result:

```text
1: SDD
2: GDD
...
```

## 💡 Hints:

+ Ask yourself in this order: is there something that already says if it's right? Is there a number to improve? If there's neither, what do you have to decide first?

+ In one of the situations, two methods can be right. It depends on if somebody has already decided what should happen.
