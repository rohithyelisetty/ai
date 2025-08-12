import sys; args = sys.argv[1:]

idx = int(args[0]) - 50

reglist = [
    r"/(\w)*\w*\1\w*/i",
    r"/(\w)*(\w*\1){3}\w*/i",
    r"/^(0|1)([01]*\1)*$/",
    r"/\b(?=\w*cat)\w{6}\b/i",
    r"/\b(?=\w*bri)(?=\w*ing)\w{5,9}\b/i",
    r"/\b((?!cat)\w){6}\b/i",
    r"/\b((\w)(?!\w*\2))+\b/i",
    r"/^(1(?!0011)|0)*$/",
    r"/\w*([aeiou])(?!\1)[aeiou]\w*/i",
    r"/^(?!.*1.1)[01]*$/"
    ]

if idx < len(reglist):
    print(reglist[idx])
    
#Rohith Yelisetty, pd 3, 2025