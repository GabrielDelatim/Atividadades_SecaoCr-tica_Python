import multiprocessing
import time
import random

vlr =0
semaforo= None

def init(vl, s):
    global vlr
    global semaforo
    vlr = vl
    semaforo = s

def pessoa(id):
    global semaforo
    
    andando(id)
    
    with semaforo:
        abrir_porta(id)
    
    passou_porta(id)


def andando(id):
   
    distancia = 200
    percorrido = 0

    print(f"Pessoa {id+1} começou a andar")

    while percorrido < distancia:

        velocidade = random.randint(4,6)

        percorrido += velocidade

        if percorrido > distancia:
            percorrido = distancia

        print(
            f"Pessoa {id+1} andou "
            f"{velocidade}m nesse segundo "
            f"(total: {percorrido}m)"
        )

        time.sleep(1)

    print(f"Pessoa {id+1} chegou na porta")
def abrir_porta(id):
    
    print('Pessoa',id+1,'abrindo a porta')
    tempo_abrir = random.randint(1000, 2000)
    tempo_abrir = tempo_abrir / 1000  
    time.sleep(tempo_abrir)

def passou_porta(id):
    print(f"Pessoa {id+1} passou pela porta")
    

def main():
    i=0
    params = [0]*4
    
    valor = multiprocessing.Value('i',0)
    
    for i in range(4):
        params[i]=i
    
    with multiprocessing.Manager() as manager:
        sem=manager.Semaphore(1)
        with multiprocessing.Pool(processes=4, initializer=init, initargs=(valor,sem)) as pool:
            pool.map(pessoa, params)
    
    
if __name__ == "__main__":
    main()