"""
@file gameOfLife.py

@brief Implementação do Game of Life.

Este módulo implementa:
- versão sequencial
- versão paralela utilizando multiprocessing

A versão paralela divide a grelha entre vários
processos para acelerar o cálculo das gerações.
"""

from multiprocessing import (
    Process,
    Barrier,
    Manager
)


def count_neighbors(grid, r, c):
    """
    @brief Conta os vizinhos vivos de uma célula.

    Cada célula verifica os seus 8 vizinhos
    adjacentes na grelha.

    @param grid Grelha atual do jogo.
    @param r Linha da célula.
    @param c Coluna da célula.

    @return Número de vizinhos vivos.
    """

    rows = len(grid)
    cols = len(grid[0])

    count = 0

    # percorrer vizinhos
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):

            # ignorar célula atual
            if dr == 0 and dc == 0:
                continue

            nr, nc = r + dr, c + dc

            # verificar limites da grelha
            if 0 <= nr < rows and 0 <= nc < cols:
                count += grid[nr][nc]

    return count


def game_of_life_sequential(
        grid,
        generations
):
    """
    @brief Executa o Game of Life
    de forma sequencial.

    A simulação aplica as regras do jogo
    geração após geração.

    Regras:
    - menos de 2 vizinhos -> morre
    - mais de 3 vizinhos -> morre
    - 2 ou 3 vizinhos -> sobrevive
    - exatamente 3 vizinhos -> nasce

    @param grid Grelha inicial.
    @param generations Número de gerações.

    @return Grelha final após simulação.
    """

    rows = len(grid)
    cols = len(grid[0])

    current = [row[:] for row in grid]

    # executar gerações
    for _ in range(generations):

        new = [
            [0] * cols
            for _ in range(rows)
        ]

        # percorrer grelha
        for r in range(rows):
            for c in range(cols):

                neighbors = count_neighbors(
                    current,
                    r,
                    c
                )

                # -------------------------
                # CÉLULA VIVA
                # -------------------------

                if current[r][c] == 1:

                    # morte
                    if neighbors < 2 or neighbors > 3:
                        new[r][c] = 0

                    # sobrevivência
                    else:
                        new[r][c] = 1

                # -------------------------
                # CÉLULA MORTA
                # -------------------------

                else:

                    # nascimento
                    if neighbors == 3:
                        new[r][c] = 1

        current = new

    return current


def _worker_gol(
        start_row,
        end_row,
        shared,
        barrier,
        generations,
        worker_id
):
    """
    @brief Worker responsável por calcular
    uma região da grelha.

    Cada processo calcula apenas um conjunto
    de linhas da grelha.

    Os processos sincronizam-se através
    de uma Barrier entre gerações.

    @param start_row Linha inicial.
    @param end_row Linha final.
    @param shared Estruturas partilhadas.
    @param barrier Barrier de sincronização.
    @param generations Número de gerações.
    @param worker_id Identificador do processo.

    @return None
    """

    for _ in range(generations):

        current = shared["current"]
        new = shared["new"]

        cols = len(current[0])

        # calcular região atribuída
        for r in range(start_row, end_row):

            row_result = []

            for c in range(cols):

                neighbors = count_neighbors(
                    current,
                    r,
                    c
                )

                # -------------------------
                # CÉLULA VIVA
                # -------------------------

                if current[r][c] == 1:

                    if neighbors < 2 or neighbors > 3:
                        row_result.append(0)
                    else:
                        row_result.append(1)

                # -------------------------
                # CÉLULA MORTA
                # -------------------------

                else:

                    if neighbors == 3:
                        row_result.append(1)
                    else:
                        row_result.append(0)

            # atualizar linha calculada
            new[r] = row_result

        # esperar todos os processos
        barrier.wait()

        # apenas um processo troca grelhas
        if worker_id == 0:

            shared["current"], shared["new"] = (
                shared["new"],
                shared["current"]
            )

        # esperar troca terminar
        barrier.wait()


def game_of_life_parallel(
        grid,
        generations,
        workers
):
    """
    @brief Executa o Game of Life
    em paralelo.

    A grelha é dividida entre múltiplos
    processos.

    Cada processo calcula apenas uma parte
    da grelha.

    É utilizado multiprocessing para obter
    paralelismo real.

    @param grid Grelha inicial.
    @param generations Número de gerações.
    @param workers Número de processos.

    @return Grelha final após simulação.
    """

    rows = len(grid)
    cols = len(grid[0])

    manager = Manager()

    # grelha atual partilhada
    current = manager.list(
        [row[:] for row in grid]
    )

    # próxima geração
    new = manager.list(
        [
            [0] * cols
            for _ in range(rows)
        ]
    )

    # estruturas partilhadas
    shared = manager.dict({
        "current": current,
        "new": new
    })

    # barrier para sincronização
    barrier = Barrier(workers)

    processes = []

    # divisão da grelha
    chunk = rows // workers

    # criar processos
    for i in range(workers):

        start_row = i * chunk

        # último processo recebe resto
        if i == workers - 1:
            end_row = rows
        else:
            end_row = (i + 1) * chunk

        p = Process(
            target=_worker_gol,
            args=(
                start_row,
                end_row,
                shared,
                barrier,
                generations,
                i
            )
        )

        p.start()

        processes.append(p)

    # esperar processos terminarem
    for p in processes:
        p.join()

    return [
        list(row)
        for row in shared["current"]
    ]


if __name__ == "__main__":
    """
    @brief Ponto de entrada do módulo.

    Não executa nenhuma ação diretamente.
    """

    pass