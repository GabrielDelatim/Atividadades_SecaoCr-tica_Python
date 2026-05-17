import multiprocessing
import time
import random

pista = None
equipes = None

def init(p, eq):
    global pista
    global equipes
    pista = p 
    equipes = eq

def carro(info):
    
    numero, equipe = info

    global pista
    global equipes

    print(f"Carro {numero} da {equipe} aguardando")

    with pista:

        with equipes[equipe]:

            print(f"Carro {numero} da {equipe} entrou")

            for volta in range(1,4):

                tempo = random.randint(1,5)

                time.sleep(tempo)

                print(
                    f"Carro {numero} da {equipe} "
                    f"fez volta {volta} em {tempo}s"
                )

            print(f"Carro {numero} da {equipe} saiu")
    
def main():
    carros = [
        (1,"Ferrari"),
        (2,"Ferrari"),

        (1,"Mercedes"),
        (2,"Mercedes"),

        (1,"RedBull"),
        (2,"RedBull"),

        (1,"McLaren"),
        (2,"McLaren"),

        (1,"Alpine"),
        (2,"Alpine"),

        (1,"Aston"),
        (2,"Aston"),

        (1,"Williams"),
        (2,"Williams")
    ]
    
    with multiprocessing.Manager() as manager:

        pista_sem = manager.Semaphore(5)

        equipes_sem = {
            "Ferrari": manager.Semaphore(1),
            "Mercedes": manager.Semaphore(1),
            "RedBull": manager.Semaphore(1),
            "McLaren": manager.Semaphore(1),
            "Alpine": manager.Semaphore(1),
            "Aston": manager.Semaphore(1),
            "Williams": manager.Semaphore(1)
        }

        with multiprocessing.Pool(
            processes=14,
            initializer=init,
            initargs=(pista_sem, equipes_sem)
        ) as pool:

            pool.map(carro, carros)
        
if __name__=="__main__":
    main()
        

        

