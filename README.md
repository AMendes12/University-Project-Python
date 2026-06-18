# CPD - Projeto de Computação Paralela e Distribuída

## Descrição

Este projeto foi desenvolvido no âmbito da unidade curricular de Computação Paralela e Distribuída (CPD) e tem como objetivo explorar conceitos de paralelização, concorrência e sistemas distribuídos através da implementação de diferentes algoritmos e serviços em Python.

O projeto compara abordagens sequenciais e paralelas para avaliar o impacto da utilização de múltiplos processos no desempenho computacional.

## Funcionalidades

### Procura de Números Primos
- Implementação sequencial.
- Implementação paralela utilizando multiprocessing.
- Comparação de desempenho entre abordagens.

### Conway's Game of Life
- Simulação do autómato celular de Conway.
- Versão sequencial.
- Versão paralela para processamento distribuído da grelha.

### Sistema Cliente-Servidor
- Comunicação através de sockets TCP.
- Execução remota de métodos.
- Troca de mensagens entre cliente e servidor.

### Testes e Avaliação
- Testes automatizados para validação das funcionalidades.
- Benchmarks para análise de desempenho.
- Comparação entre execução sequencial e paralela.

## Tecnologias Utilizadas

- Python 3
- Multiprocessing
- Sockets TCP
- Unittest

## Objetivos

- Aplicar conceitos de computação paralela e distribuída.
- Analisar ganhos de desempenho obtidos através da paralelização.
- Desenvolver sistemas cliente-servidor utilizando comunicação em rede.
- Implementar e testar algoritmos concorrentes.

## Como Executar

### Executar o Servidor
  python server.py
### Executar o Cliente
  python client.py
### Executar os Testes
 python -m unittest discover
 
## Estrutura do Projeto
.
├── client/
├── server/
├── primes/
├── game_of_life/
├── tests/
├── benchmarks/


