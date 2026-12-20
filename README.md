# Esoteric Programming Languages

## What is an Esoteric Programming Language?

An esoteric programming language, or esolang, is a programming language whose purpose
is not to be practically used, but instead to explore new ideas for programming,
be difficult to program in, or make someone laugh.

Essentially, these are fun time-wasters. Sometimes a language has a fascinating design
principle, but they tend to be just for fun more than anything.

In this read-through, we'll cover some popular esolangs and what a characteristic
`Hello, world` program looks like for each of them. We'll cover them in increasing order
of separation from a commonly used, well-understood programming language.

You'll notice that, for most of these languages, there is not a provided
compiler or interpreter (unlike C, with gcc, or Python, with the C Python interpreter). Most of these are just
[*language specifications*](https://en.wikipedia.org/wiki/Programming_language_specification),
which means they describe the structure and semantics of the programming language.
They do *not* describe how an interpreter or compiler has to actually implement
those structures or semantics. We will be relying on some existing, public
implementations of these esolangs (except for one which we will write ourselves).

> If you have ever seen the C or C++ standard say something is "implementation defined" or has
> "undefined behavior", this is when the compiler determines behavior (often to most
> efficiently implement the rest of the compiler).

## Languages We Will Covered

- C
- Javascript
- LOLCODE
- Shakespeare Programming Language
- Piet
- Brainfuck

## C

While many people initially struggle to understand C, this is *not* an esoteric
programming language. C is a traditional, high-level programming language,
the lingua franca of all of them.

> The words "high-level" and "low-level" get thrown around a lot when it comes to
> programming languages. The only official "low-level" languages are assembly languages.
> Any language that abstracts over the computer's hardware instructions can be considered
> high level; though the terminology has become a lot more muddled lately, and it can be
> considered acceptable to call certain *systems languages* "low-level" if their code
> can be somewhat translated directly to hardware (this is not always the case).
> There's a [nice blurb on Wikipedia](https://en.wikipedia.org/wiki/Low-level_programming_language#C_programming_language)
> discussing this.

Here's a traditional `Hello, world` for C:

```c
#include <stdio.h>

int main() {
    printf("Hello, world!\n");
    return 0;
}
```

The structure and semantics of this should appear similar even if you have never
programmed in C before. It should be clear what is a function, what is a statement,
the string in question, and the way that string is printed to standard output.

We would actually create the output `"Hello, world!"` by compiling source code into an executable
via a standard C compiler; gcc or Clang are the most popular.

```bash
gcc c/hello_world.c -o c/hello
./c/hello                       # Hello, world!
```

A a reminder, this is not an esolang. However, it's nice to have a point of comparison moving forward.

## Javascript

Wait, Javascript's not an esolang either, right?

Right?

Well...it turns out that Javascript has some interesting language design choices
that permit writing it in an esoteric manner. This is colloquially known as
[JSFuck](https://jsfuck.com/). In this standard of Javascript, every single
program is written only with the following characters: `()[]!+`.

So, how is this possible? We will first consider how to turn an arbitrary string
into a string of these characters, letter by letter.

Consider the letter `a`. We can produce the string `'a'` in the following way:

```js
'a'                 // Just the letter a.
'false'[1]          // Which is the second letter of 'false'.
(false+[])[1]       // ...which we can get as a string by adding an empty list.
(![]+[])[1]         // Negating most things in JS is false.
(![]+[])[+true]     // Prefixing the true operator treats it as a number, which is 1.
(![]+[])[+!false]   // But we can treat this in terms of what's false...
(![]+[])[+!![]]     // Which we already know how to consider in terms of ()[]!+.
```

Take that last line and paste it into a JS REPL interpreter, or just use node to run
[steps.js](./javascript/steps.js). It does indeed return the string `'a'`.

Getting other characters is a bit harder. You can see some ways of mapping each ASCII
character to just `()[]!+` at [JSFuck's source code](https://github.com/aemkei/jsfuck/blob/main/jsfuck.js).
However, if you accept that we can get any indiviudal ASCII character in this way,
then getting a string is easy: you just concatenate with the `+` operator, which we are
allowed to use.

Of course, a string by itself is not a valid program. We can translate any JS program
into JSFuck, though, given any string can be converted into those six characters.

Suppose we have the following Javascript program:

```js
Console.log('Hello, world!')
```

This is one way to print out "Hello, world" in JS. Not particularly esoteric.
What we can do, though, is treat *the source code of any JS program* as a string
and pass it to an `eval`-esque function that executes the program:

```js
Function("Console.log('Hello, world!')")()
```

Now the question is the following: how do we convert `Function(...)()` into these characters?
`Function()` is a constructor for a function, so we need to access the constructor of any
function in JS. In JS, the properties of an object are accessible in brackets notation like a
dictionary (since objects are basically dictionaries in JS). Since each object in JS has an "at"
property (also expressible in dot notation). So, we can do the following conversion:

```
Function("Console.log('Hello, world!')")()                  // What we had before
[]["at"]["constructor"]("Console.log('Hello, world!')")()   // We access the constructor of the '.' notation on an empty list
```

This is horrendous, but we can translate each of those individual strings into series of `[]()!+`.
This means *any JS program can be written in this way*. I think that's sufficiently esoteric.

## LOLCODE

Some esolangs are structured like a normal programming language but are just
a bit silly in terms of their keywords. [LOLCODE](https://lolcode.org/)
is a perfect example of this.

> See its [specification here](https://github.com/justinmeza/lolcode-spec/blob/master/v1.3/lolcode-spec-v1.3.md).

LOLCODE is similar to many other high-level programming languages,
but the catch is that every keyword is based off of cringe 2000s humor.
Below is the example Hello, World program:

```lolcode
HAI 1.3
  CAN HAS STDIO?
  VISIBLE "HAI WORLD!!!1!"
KTHXBYE
```

Here is a more complex version that shows off some more language features:

```lolcode
```


## Shakespeare Programming Language

See [the specification for Shakespeare Programming Language (SPL)](https://esolangs.org/wiki/Shakespeare).

SPL tries to make programming be as beautifully written as a Shakespeare play.
It enforces a structure with a title, declared characters, acts, and scenes.
Actual programming occurs by having characters enter the scene and speak to one another.

In essence, each of the characters act as registers and assign over the value of
who they are speaking to
with statements like `Thou art ...`. Nouns are assigned -1 or 1 based on their
semantic meaning, and associated good or bad nouns double that value repeatedly.
Characters can refer to other characters as a storage tactic.

If you want to go so far as conditional branching, there is in fact a method of doing so
using the scenes as `goto` markers.

SPL enforces the names of the characters and has a limited set of adjectives and nouns,
so we took the liberty of adding a few to make it more interesting (and tailored to a Notre Dame
audience).

See [`hello_world.spl`](./shakespeare/hello_world.spl) for a fun script (literally) that
prints `Hello World` according to the specification.

## Brainfuck

See [the specification](https://esolangs.org/wiki/brainfuck).

## Piet

Piet has 20 colors (red, yellow, green, cyan, blue, magenta, white and black).
- There are six hues and three lightness cycles.
- hues go from L to R as shown above and lightness goes light - normal - dark.
- nonstandard colors are treated the same as white (or black).

Piet code is a graphic of colors. Each pixel of color is significant.
Piet uses the term "codel" to indicate a block of colors logically equivalent
to a single pixel of code.

The color block is the unit of Piet code. This is a contiguous block of any number
of codels of one color.

Piet uses a stack of integers for storage which can be outut as unicode character values.
The stack is logically infinite but may be implementationally bounded.

Piet interpretation follows a direction pointer starting at the upper left codel
and pointing right.
- possible directions are up, down, left, or right
- there is also a *codel chooser*, which is initially pointing left (and may also point right).

These two work together in the following way:
1. The interpreter finds the edge of the current color block which is furthest
in the direction of the driection pointer.
2. The interpreter finds the codel (color) of the current color block on that edge
which is furthest to the **CC's direction of the DP's direction of travel**.
    - i.e., if the DP is pointing right and CC left, then from the DP's perspective,
    it looks to its left, which is the uppermost codel.
3. The interpreter travels from that codel into the color block containing the codel
immediately in the direction of the DP.

Here's what the colors mean:
- each color (nonwhite and nonblack) represents an integer *equal to the number of
codels in that block*.
    - When the interpreter encounters a number it does not actually do anything with it.
    - The max size of integers is notionally infinite.
- Black colors restrict program flow.
    - If the Piet interpeter tries to move into a black block or off an edge, it is stopped
    and the CC is toggled.
    - The interpreter then moves from its current block again. If it fails again,
    the DP is moved clockwise.
    - This alternates back and forth until 8 attempts has reached, at which point it terminates.
- White colors allow the interpreter to pass through unhindered.
    - The interpreter goes in a straight line until it hits a colored pixel or edge.
- commands are defined by transition between colors and the number of
steps along the hue or lightness cycle.
    - number of hue changes and lightness changes can do one of 18 actions.

## Chef Language
