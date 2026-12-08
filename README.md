# ESCAPE-FROM-CIN

> Um jogo de plataforma no estilo *endless runner*, desenvolvido em Python com Pygame, no qual o jogador precisa escapar de inimigos, coletar itens e reunir as letras C, I e N para alcançar a vitória.

## Equipe

| Integrante | Contribuição |
|---|---|
| Nome do integrante 1 | A definir |
| Nome do integrante 2 | A definir |
| Nome do integrante 3 | A definir |
| Nome do integrante 4 | A definir |
| Nome do integrante 5 | A definir |

## Sobre o projeto

O **Escape From CIn** é um jogo do gênero *endless runner*, desenvolvido como projeto da disciplina [nome da disciplina].

O objetivo do jogador é sobreviver aos desafios apresentados durante a partida, evitando inimigos e coletando itens que auxiliam no progresso. Para alcançar a vitória, é necessário reunir as três letras que formam a sigla CIn.

Ao longo do jogo, o jogador encontra diferentes tipos de inimigos e itens coletáveis, enquanto o cenário se movimenta continuamente, aumentando o desafio de sobrevivência.

### Funcionalidades

- Movimentação do personagem.
- Cenário com rolagem horizontal contínua.
- Diferentes tipos de inimigos.
- Sistema de colisões e dano.
- Coleta de itens de vida e velocidade.
- Sistema de coleta das letras C, I e N.
- Interface com informações da partida.
- Condições de vitória e derrota.

## Galeria

Abaixo estão algumas capturas de tela do jogo em funcionamento.

### Tela de jogo


### Inimigos e sistema de coleta


### Tela de vitória

### Tela de derrota

## Arquitetura do projeto

O projeto foi organizado de maneira modular, separando as responsabilidades entre os arquivos e classes. Essa organização facilita a manutenção, a compreensão e a evolução do código.

### Organização dos arquivos

| Arquivo / Diretório | Responsabilidade |
|---|---|
| `main.py` | Controla a execução principal do jogo, coordenando os componentes e o fluxo da partida. |
| `classes/` | Reúne as classes responsáveis pelas entidades e sistemas do jogo, como jogador, inimigos, cenário, interface e coletáveis. |
| `classes/coletaveis.py` | Responsável pela criação, movimentação e gerenciamento dos itens coletáveis. |
| `classes/cenario.py` | Define o sprite e a lógica de movimentação do cenário. |
| `classes/interface.py` | Responsável pelos elementos visuais da interface e pelas informações da partida. |
| `classes/menu.py` | Sprites e configurações do menu são implementadas. |
| `classes/game_object` | Define as variáveis constantes que serão usadas por outras classes. |
| `utils/colision.py` | Centraliza a lógica de detecção e tratamento das colisões. |
| `assets/` | Armazena os recursos gráficos utilizados no jogo, como sprites, imagens e cenários. |



## Tecnologias e ferramentas

| Tecnologia / Ferramenta | Utilização e justificativa |
|---|---|
| Python | Linguagem utilizada no desenvolvimento por sua sintaxe acessível e suporte à programação orientada a objetos. |
| Pygame | Biblioteca utilizada para criação da janela, gerenciamento de eventos, movimentação, colisões e renderização dos elementos do jogo. |
| Git | Utilizado para controle de versão e acompanhamento das alterações realizadas durante o desenvolvimento. |
| GitHub | Utilizado para hospedar o repositório e facilitar a colaboração entre os integrantes. |
| VS CODE | Ambiente utilizado para escrever, editar e depurar o código. |

## Divisão de trabalho

O desenvolvimento foi realizado de forma colaborativa, com as responsabilidades distribuídas entre os integrantes.

| Integrante | Atividades realizadas |
|---|---|
| Nome do integrante 1 | Descrever as funcionalidades desenvolvidas. |
| Nome do integrante 2 | Descrever as funcionalidades desenvolvidas. |
| Nome do integrante 3 | Descrever as funcionalidades desenvolvidas. |
| Nome do integrante 4 | Descrever as funcionalidades desenvolvidas. |

## Conceitos da disciplina aplicados

Durante o desenvolvimento, foram utilizados conceitos estudados na disciplina, aplicados diretamente na construção das funcionalidades do jogo.

| Conceito | Aplicação no projeto |
|---|---|
| Programação Orientada a Objetos | Representação dos elementos do jogo por meio de classes, como jogador, inimigos, coletáveis e interface. |
| Classes e objetos | Criação de instâncias que representam os diferentes elementos presentes na partida. |
| Encapsulamento | Organização dos atributos e métodos responsáveis pelo estado e comportamento dos objetos. |
| Estruturas condicionais | Verificação de colisões, estados do jogador e condições de vitória e derrota. |
| Estruturas de repetição | Atualização contínua dos elementos durante o ciclo de execução do jogo. |
| Listas | Armazenamento e gerenciamento de múltiplos elementos, como inimigos e coletáveis. |
| Dicionários | Organização de informações associadas aos diferentes tipos de coletáveis. |
| Funções e modularização | Separação das responsabilidades em funções, métodos e módulos. |


## Desafios e lições aprendidas

### 1. Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?


### 2. Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?

### 3. Quais foram as lições aprendidas durante o projeto?


## Como executar o projeto

### Pré-requisitos

- Python instalado.
- Biblioteca Pygame instalada.

### Instalação

Instale a biblioteca necessária:

    pip install pygame

### Execução

Na pasta principal do projeto, execute:

    python main.py


