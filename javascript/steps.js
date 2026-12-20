console.log("a") // target.
console.log("false"[1]) // second character of "false" is a.
console.log((false+[])[1]) // can turn false into a string by adding an array ???)
console.log((![]+[])[1]) // can get false by negating an empty array.
console.log((![]+[])[+true]) // can get 1 by using true.
console.log((![]+[])[+!![]]) // can get true by negating false.


// In this way, it's clear how to turn most strings into series of these
// characters, since we have + signs to perform addition.

// We can execute a string in Javascript by using an evaluation function:
Function('console.log("a")')();

// To actually get the keyword Function using these characters,
// recognize that Function is the constructor for a function.
// Every object has an "at" property, and you can get its constructor
// in the following (frankly hideous) way.
[]["at"]["constructor"]('console.log("a")')()

// So, by expanding each character of each string similar to "a" above
// in the above line of code, you get valid javascript written entirely
// using []!()+.
