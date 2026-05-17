import multiprocessing
import time
direc = ["pela esquerda","pela direita", "de baixo para cima","de cima para baixo"]
valor = 0
sem = None

def init(vl,s):
    global valor
    global sem
    valor = vl
    sem = s   
        
    
def carro(id):
     global direc
     global sem
     global valor
     with sem:
        valor.value=id
        print (f"Carro {id+1} atravessando  {direc[valor.value]}")
        time.sleep(0.1)
        print(f"Carro {id+1} saiu do cruzamento")
def main():
    
    params: int = [0]*4
    
    valr = multiprocessing.Value('i', 0)

    for i in range(4):
        params[i] = i 
    
    with multiprocessing.Manager() as manager:
        sem = manager.Semaphore(1)
        with multiprocessing.Pool(processes=4, initializer=init, initargs=(valr,sem)) as pool:
            pool.map(carro, params)
    
if __name__=="__main__":
    main()