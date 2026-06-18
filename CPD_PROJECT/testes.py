"""
@file testes.py

@brief Testes automáticos do projeto.

Este módulo utiliza unittest para validar:
- algoritmos de números primos
- Game of Life
- versões sequenciais
- versões paralelas

Os testes garantem:
- corretude dos resultados
- consistência entre implementações
- estabilidade do sistema
"""

import unittest

from primos import (
    is_prime,
    find_max_prime_sequential,
    find_max_prime_parallel
)

from gameOfLife import (
    game_of_life_sequential,
    game_of_life_parallel
)


class TestPrimos(unittest.TestCase):
    """
    @brief Testes relacionados com números primos.

    Esta classe valida:
    - verificação de primalidade
    - procura sequencial
    - procura paralela
    """

    def test_is_prime_true(self):
        """
        @brief Verifica números primos válidos.

        O teste confirma que a função
        is_prime devolve True para
        números primos conhecidos.

        @return None
        """

        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertTrue(is_prime(5))
        self.assertTrue(is_prime(7))
        self.assertTrue(is_prime(11))

    def test_is_prime_false(self):
        """
        @brief Verifica números não primos.

        O teste confirma que a função
        is_prime devolve False para
        números não primos.

        @return None
        """

        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(9))
        self.assertFalse(is_prime(15))

    def test_find_max_prime(self):
        """
        @brief Testa a procura sequencial
        de números primos.

        O teste verifica se o resultado
        encontrado é efetivamente primo.

        @return None
        """

        result = find_max_prime_sequential(1)

        self.assertTrue(is_prime(result))

    def test_find_max_prime_parallel(self):
        """
        @brief Testa a procura paralela
        de números primos.

        O teste verifica se o resultado
        encontrado é efetivamente primo.

        @return None
        """

        result = find_max_prime_parallel(
            1,
            4
        )

        self.assertTrue(is_prime(result))


class TestGameOfLife(unittest.TestCase):
    """
    @brief Testes relacionados com
    Game of Life.

    Esta classe valida:
    - implementação sequencial
    - implementação paralela
    - consistência entre versões
    """

    def test_game_of_life_sequential(self):
        """
        @brief Testa o Game of Life
        sequencial.

        O teste utiliza o padrão:
        - blinker

        O padrão deve alternar entre:
        - vertical
        - horizontal

        @return None
        """

        grid = [
            [0, 1, 0],
            [0, 1, 0],
            [0, 1, 0]
        ]

        expected = [
            [0, 0, 0],
            [1, 1, 1],
            [0, 0, 0]
        ]

        result = game_of_life_sequential(
            grid,
            1
        )

        self.assertEqual(result, expected)

    def test_game_of_life_parallel(self):
        """
        @brief Testa o Game of Life
        paralelo.

        O teste valida se a implementação
        paralela produz o resultado esperado.

        @return None
        """

        grid = [
            [0, 1, 0],
            [0, 1, 0],
            [0, 1, 0]
        ]

        expected = [
            [0, 0, 0],
            [1, 1, 1],
            [0, 0, 0]
        ]

        result = game_of_life_parallel(
            grid,
            1,
            2
        )

        self.assertEqual(result, expected)

    def test_parallel_equals_sequential(self):
        """
        @brief Compara versões sequencial
        e paralela.

        O teste verifica se ambas as versões
        produzem exatamente o mesmo resultado.

        @return None
        """

        grid = [
            [0, 1, 0],
            [0, 1, 0],
            [0, 1, 0]
        ]

        seq = game_of_life_sequential(
            grid,
            5
        )

        par = game_of_life_parallel(
            grid,
            5,
            2
        )

        self.assertEqual(seq, par)


if __name__ == "__main__":
    """
    @brief Ponto de entrada dos testes.

    Executa todos os testes automáticos.
    """

    unittest.main()