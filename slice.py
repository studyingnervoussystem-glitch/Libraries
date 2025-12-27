import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:]: #start and end of list
    print("hello, my name is", arg)
# will give: hello, my name is Deepak
# hello, my name is regmi if typed python slice.py Deepak regmi on terminal

