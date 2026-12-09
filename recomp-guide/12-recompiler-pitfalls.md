[← Guide](README.md)

# 12. Recompiler pitfalls

Bugs a static recompilation causes that the original game never had, found in DBZ's PS2 recompiler (`tools/iwrecomp`). Most apply to any recompiler that turns machine code into C.

## Registers a call gives back

**The bug:** in Budokai 4, the player's fighter turned on its blue guard by itself and lost its ki, at a random moment.

**The cause:** after a call, the recompiled code read the callee-saved registers back from the CPU structure (`c->r[...]`), because the callee could change them. But on the paths where the callee left one alone, the structure still held an **old** value: the caller had never stored its own copy before the call. Here the register held the fighter's pointer, so the game read its input from the wrong place.

**The rule:** every register read back after a call must be stored before it. In DBZ's `emit.py`, `call_store` now stores what `call_reload` reads.

**How it was found:**

1. The same idle fight in an emulator and in the port. Only the port went into the guard, so the bug was the port's.
2. Logging when the state changed, with the call stack, showed which function decided it.
3. Logging that function's input showed it running with **another fighter's address**, and then the call where the address went stale.

## Symptoms that point to the recompiler

| Symptom | Suspect |
|:--|:--|
| A bug at a random moment, different each run | A stale register or uninitialized memory, not the game's logic |
| The same on every platform of the port, absent in an emulator | The recompiler or the runtime, not Android |
| Wrong only in one version of the game | The [address map](11-our-workflow.md#game-versions-and-mods) of that version |
| A function gets a pointer that belongs to something else | A register not stored around a call |

## Other lessons

| Lesson | Why |
|:--|:--|
| **Do not trust the return address register** in recompiled code to know the caller | It is not kept up to date. Build with a stack of function entries (DBZ: `-DIW_FN_STACK`) to get the real call stack |
| **Answer every piece of hardware the game asks about** | DBZ read the second controller port. Answering zeros meant "every button held" |
| **Generated code is regenerated, never edited** | Debug lines added to generated files disappear at the next build: put the fix in the recompiler or the runtime |
| **Never copy the base runtime over a version's generated copy** | The copy for Budokai 4 has its addresses moved; overwriting it breaks the build |
| **Floating point is not the PS2's** | The PS2 has no denormals, infinities or NaN, and clamps instead. Compare with an emulator before blaming logic |
| **Keep the game's logic at its own pace and drop drawing, not steps** | DBZ skips drawing some pictures when the device is slow (render decimation), so the game never runs slower |

## Debug switches worth having from day one

| Switch | Gives |
|:--|:--|
| Watch a memory word | Every change, with the frame |
| Trace the input the game reads | What the controller really sent |
| Function stack | Who called whom, at a point you mark |
| Bare mode | The game without the port's extras |
| Scripted input | The same test, again and again |

They cost nothing when off. Read them from the environment on a computer, and from a file in the app's folder on Android (see [field notes](10-thor-field-notes.md#debugging-on-the-device)).
