import os
import sys
import tty
import termios
import argparse

def get_ch():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    return ch

def main(filename):
    command = ''
    with open(filename) as f:
        command = f.read()
    
    stack = []
    data = [0]
    i = 0
    ptr = 0

    while i < len(command):
        if command[i] == '<':
            if ptr > 0:
                ptr -= 1
        elif command[i] == '>':
            ptr += 1
            if ptr == len(data):
                data.append(0)
        elif command[i] == '+':
            data[ptr] = (data[ptr] + 1) % 256
        elif command[i] == '-':
            data[ptr] = (data[ptr] - 1) % 256
        elif command[i] == '.':
            sys.stdout.write(chr(data[ptr]))
        elif command[i] == ',':
            data[ptr] = get_ch()
        elif command[i] == '[':
            stack.append(i)
            if data[ptr] == 0:
                length = len(stack) - 1
                while len(stack) != length:
                    i += 1
                    if command[i] == '[':
                        stack.append(i)
                    elif command[i] == ']':
                        stack.pop(i)
        elif command[i] == ']':
            jump_back = stack.pop()
            if data[ptr] != 0:
                i = jump_back
                stack.append(i)
        else:
            pass

        i += 1

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('filename')

    args = parser.parse_args()
    main(args.filename)
