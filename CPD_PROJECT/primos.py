"""
@file primos.py

@brief Implementação de algoritmos relacionados
com números primos.

Este módulo implementa:
- verificação de primalidade
- procura sequencial de números primos
- procura paralela utilizando multiprocessing

A versão paralela divide o espaço de procura
entre vários processos.
"""

import time

from multiprocessing import (
    Process,
    Value,
    Lock
)


def is_prime(n: int) -> bool:
    """
    @brief Verifica se um número é primo.

    Um número primo:
    - é maior que 1
    - só é divisível por 1 e por ele próprio

    A função utiliza otimizações:
    - elimina números pares
    - elimina múltiplos de 3
    - verifica divisores usando incrementos de 6

    @param n Número a verificar.

    @return True se o número for primo,
            False caso contrário.
    """

    # números menores que 2
    if n < 2:
        return False

    # casos simples
    if n in (2, 3):
        return True

    # eliminar pares e múltiplos de 3
    if n % 2 == 0 or n % 3 == 0:
        return False

    divisor = 5

    # verificar divisores
    while divisor * divisor <= n:

        if (
            n % divisor == 0
            or
            n % (divisor + 2) == 0
        ):
            return False

        divisor += 6

    return True


def find_max_prime_sequential(
        timeout: int
) -> int:
    """
    @brief Procura o maior número primo
    de forma sequencial.

    A função executa durante um período
    limitado de tempo.

    Durante esse tempo:
    - testa números consecutivos
    - guarda o maior primo encontrado

    @param timeout Tempo máximo de execução
                   em segundos.

    @return Maior número primo encontrado.
    """

    start = time.time()

    n = 2

    best = 0

    # executar até atingir timeout
    while time.time() - start < timeout:

        if is_prime(n):
            best = n

        n += 1

    return best


def _worker_search(
        start_n: int,
        step: int,
        timeout: float,
        best: Value,
        lock: Lock,
        start_time: float
):
    """
    @brief Worker responsável pela procura
    paralela de números primos.

    Cada processo:
    - testa apenas parte do espaço de procura
    - avança utilizando um step fixo
    - atualiza o melhor primo encontrado

    O acesso ao valor partilhado é protegido
    por Lock para evitar race conditions.

    @param start_n Primeiro número a testar.
    @param step Incremento entre testes.
    @param timeout Tempo máximo de execução.
    @param best Melhor primo encontrado.
    @param lock Lock de sincronização.
    @param start_time Tempo inicial.

    @return None
    """

    n = start_n

    # executar até timeout
    while time.time() - start_time < timeout:

        if is_prime(n):

            # região crítica
            with lock:

                if n > best.value:
                    best.value = n

        n += step


def find_max_prime_parallel(
        timeout: int,
        workers: int
) -> int:
    """
    @brief Procura o maior número primo
    em paralelo.

    A função utiliza múltiplos processos
    para dividir o espaço de procura.

    Cada worker:
    - testa números diferentes
    - executa em paralelo
    - atualiza memória partilhada

    É utilizado multiprocessing para
    obter paralelismo real.

    @param timeout Tempo máximo de execução.
    @param workers Número de processos.

    @return Maior número primo encontrado.
    """

    start_time = time.time()

    # valor partilhado
    best = Value('L', 0)

    # lock para sincronização
    lock = Lock()

    procs = []

    # ---------------------------------
    # DIVISÃO DO ESPAÇO DE PROCURA
    # ---------------------------------
    #
    # worker 0:
    #   3, 3 + 2*workers, ...
    #
    # worker 1:
    #   5, 5 + 2*workers, ...
    #
    # apenas números ímpares
    # ---------------------------------

    for i in range(workers):

        start_n = 3 + 2 * i

        p = Process(
            target=_worker_search,
            args=(
                start_n,
                2 * workers,
                timeout,
                best,
                lock,
                start_time
            )
        )

        p.start()

        procs.append(p)

    # esperar processos terminarem
    for p in procs:
        p.join()

    return best.value