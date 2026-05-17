import multiprocessing
import time
import random
posi_final = 0 
semaforo = None

def init(ps_f,s):
    global posi_final
    global semaforo
    posi_final = ps_f
    semaforo=s
    
def sapo(id):
    global semaforo
    corrida(id)    
    with semaforo:
        chegada(id)
    
def corrida(id):
    global posi_final
    dist=100
    percorrido = 0 
    while percorrido < dist:
        pulo = random.randint(1,5)
        percorrido = percorrido + pulo
        print (f"Sapo {id+1} pulou {pulo}cm, já percorreu no total {percorrido}cm")
        time.sleep(0.1)
    

def chegada(id):
    posi_final.value +=1
    print(f"Sapo {id+1} chegou em #{posi_final.value}º lugar")    
    
def main():
    i=0
    params = [0]*5
    posicao = 0
    posicao = multiprocessing.Value('i', 0)
    for i in range (5):
        params[i]=i
    
    with multiprocessing.Manager() as manager:
        sem = manager.Semaphore(1)
        with multiprocessing.Pool(processes=5, initializer=init, initargs=(posicao,sem)) as pool:
            pool.map(sapo, params)
            
if __name__=="__main__":
    main()
    