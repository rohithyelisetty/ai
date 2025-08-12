import sys; args = sys.argv[1:]

idx = int(args[0]) - 40

reglist = [
    r"/^[x.o]{64}$/i",
    r"/^[xo]*\.[xo]*$/i",
    r"/^(x+o*)?\.|\.(o*x+)?$/i",
    r"/^(..)*.$/s",
    r"/^(0|1[01])([01]{2})*$/",
    r"/\w*(a[eiou]|e[aiou]|i[aeou]|o[aieu]|u[aeio])\w*/i",
    r"/^((0*1?0+)+(0*|1*)|1*)$/",
    r"/^([bc]*a[bc]*|[bc]+)$/",
    r"/^(([bc]*a[bc]*){2}|[bc])+$/",
    r"/^(2|1[02]*1)(([02]*1){2})*[02]*$/"
    ]

if idx < len(reglist):
    print(reglist[idx])
    
#Rohith Yelisetty, pd 3, 2025