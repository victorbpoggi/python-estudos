a=5 
def muda_e_imprime():
    a=7 
    print("A dentro da função: %d" % a)
print("a antes de mudar: %d" % a) 
muda_e_imprime() 
print("a depois de mudar: %d" % a) 

x = 10

def f():
    x = 5

f()
print(x)