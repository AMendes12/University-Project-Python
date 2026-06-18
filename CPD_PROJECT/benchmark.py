"""
@file benchmark.py

@brief Benchmark de desempenho para as versões
sequenciais e paralelas do projeto.

Este módulo executa testes de desempenho para:

- Procura de números primos
- Game of Life

São comparadas as implementações:
- sequenciais
- paralelas

O módulo calcula:
- tempo de execução
- speedup
- impacto do número de workers
"""

import time

from primos import (
    find_max_prime_sequential,
    find_max_prime_parallel
)

from gameOfLife import (
    game_of_life_sequential,
    game_of_life_parallel
)


def benchmark_primos():
    """
    @brief Executa benchmark da procura de números primos.

    Esta função compara:
    - versão sequencial
    - versão paralela

    A comparação é realizada utilizando
    diferentes números de workers.

    O benchmark apresenta:
    - maior primo encontrado
    - tempo de execução
    - speedup

    @return None
    """

    print("\n==============================")
    print("BENCHMARK - NÚMEROS PRIMOS")
    print("==============================")

    timeout = 5

    # -----------------------------
    # SEQUENCIAL
    # -----------------------------

    start = time.perf_counter()

    result_seq = find_max_prime_sequential(timeout)

    end = time.perf_counter()

    seq_time = end - start

    print(f"\nSequencial:")
    print(f"Maior primo: {result_seq}")
    print(f"Tempo: {seq_time:.4f} s")

    # -----------------------------
    # PARALELO
    # -----------------------------

    for workers in [2, 4, 8]:

        start = time.perf_counter()

        result_par = find_max_prime_parallel(
            timeout,
            workers
        )

        end = time.perf_counter()

        par_time = end - start

        speedup = seq_time / par_time

        print(f"\nParalelo ({workers} workers):")
        print(f"Maior primo: {result_par}")
        print(f"Tempo: {par_time:.4f} s")
        print(f"Speedup: {speedup:.2f}x")


def benchmark_game_of_life():
    """
    @brief Executa benchmark do Game of Life.

    Esta função compara:
    - implementação sequencial
    - implementação paralela

    O benchmark utiliza:
    - uma grelha de grande dimensão
    - múltiplas gerações
    - diferentes números de workers

    O benchmark apresenta:
    - tempo de execução
    - speedup

    @return None
    """

    print("\n==============================")
    print("BENCHMARK - GAME OF LIFE")
    print("==============================")

    # tamanho da grelha
    size = 200

    # criação da grelha inicial
    grid = [
        [0 for _ in range(size)]
        for _ in range(size)
    ]

    # padrão vertical simples
    for i in range(size):
        grid[i][size // 2] = 1

    generations = 100

    # -----------------------------
    # SEQUENCIAL
    # -----------------------------

    start = time.perf_counter()

    game_of_life_sequential(
        grid,
        generations
    )

    end = time.perf_counter()

    seq_time = end - start

    print(f"\nSequencial:")
    print(f"Tempo: {seq_time:.4f} s")

    # -----------------------------
    # PARALELO
    # -----------------------------

    for workers in [2, 4, 8]:

        start = time.perf_counter()

        game_of_life_parallel(
            grid,
            generations,
            workers
        )

        end = time.perf_counter()

        par_time = end - start

        speedup = seq_time / par_time

        print(f"\nParalelo ({workers} workers):")
        print(f"Tempo: {par_time:.4f} s")
        print(f"Speedup: {speedup:.2f}x")


if __name__ == "__main__":
    """
    @brief Ponto de entrada do benchmark.

    Executa:
    - benchmark dos números primos
    - benchmark do Game of Life
    """

    benchmark_primos()

    benchmark_game_of_life()