# Esoteric Programming Languages

This is a repository covering some esoteric programming languages intended for use
as background code to aid a 
presentation for the Notre Dame Linux Users Group ([NDLUG](https://ndlug.org)).
As such, installation processes and information are specific to that context.
Please follow along at [https://ndlug.org/meetings/esoteric-programming-languages/](https://ndlug.org/meetings/esoteric-programming-languages/).

## Installation

The python3 interpreter is required.

The following Makefile will install and build the LOLCODE interpreter
[lci](https://github.com/justinmeza/lci.git) into the path `lci/`
and create a virtual environment `.env` into which
[the shakespearelang interpreter](https://github.com/zmbc/shakespearelang/tree/0bfaff901b7eb5d5640bccdd294de7db50b647e6)
will be installed. The modified script [`modified-parser.py`](https://github.com/henryJ099123/esolangs/blob/main/shakespeare/modified-parser.py) will be copied into the virtual environment,
as this project uses a technically incorrect script for Shakespeare Programming Language
for demonstration purposes.

```sh
make
```

## Usage

```sh
# For C:
make c
./c/hello

# For SPL:
source .env/bin/activate
shakespeare run shakespeare/hello_world.spl
deactivate # deactivate virtual environment

# For LOLCODE:
./lci/lci lolcode/hello_world.lc

# For JS:
node javascript/hello_world.js

# For Brainfuck:
python3 brainfuck/brainfuck.py brainfuck/hello_world.bf
```

