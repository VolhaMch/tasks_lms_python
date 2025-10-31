import sys

class SkipThisFile(Exception):
   r"Tells the generator to jump to the next file in list."
   pass


def read_lines(*files):
    for file in files:
        try:
            with open(file, 'r') as f:
                while True:
                    try:
                        line = next(f)
                        yield line
                    except SkipThisFile:
                        yield ''
                        break
                    except StopIteration:
                        break
        except FileNotFoundError:
            yield f'File {f} was not found'


def display_files(*files):
    source = read_lines(*files)
    for line in source:
        print(line, end='')
        inp = input()
        if inp == 'n':
            print('NEXT')
            source.throw(SkipThisFile)


if __name__ == "__main__":
    display_files(*sys.argv[1:])
