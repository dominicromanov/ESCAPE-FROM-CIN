# ESCAPE-FROM-CIN

> Um jogo de plataforma no estilo *endless runner*, desenvolvido em Python com Pygame, no qual o jogador precisa escapar de inimigos, coletar itens e reunir as letras C, I e N para alcançar a vitória.

## Equipe

| Integrante | Contribuição |
|---|---|
| André Luiz de Moura Botelho | Desenvolvimento e implementação dos inimigos e sons |
| Dominic Romanov Barreto dos Santos | Implementação das colisões e criação da Main |
| Yuãn Rivke Miguel da Silva  |  Desenvolvimento do personagem player |
| Leonardo Alves Ribeiro | Implementação da interface e do menu|
| Davi Tavares Leão de Carvalho Barros | Implementação dos coletáveis |

## Sobre o projeto

O **Escape From CIn** é um jogo do gênero *endless runner*, desenvolvido como projeto da disciplina introdução a programação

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

<img width="1272" height="715" alt="Captura de tela de 2026-12-08 15-46-47" src="https://github.com/user-attachments/assets/27e84409-5850-4ebd-bf22-b43008d72560" />

### Inimigos e sistema de coleta
<img width="692" height="388" alt="enemycoins" src="https://github.com/user-attachments/assets/142d9231-270d-4a6a-8238-388de9acb89c" />


### Tela de vitória
<img width="1279" height="695" alt="Captura de tela de 2026-12-08 21-18-55" src="https://github.com/user-attachments/assets/86e38f79-a8a3-4f51-a538-9677a31ea6c3" />


### Tela de derrota

<img width="1279" height="695" alt="Captura de tela de 2026-12-08 21-19-14" src="https://github.com/user-attachments/assets/8a9ad767-3f9f-4078-acc2-fdad73d9aeb9" />


## Arquitetura do projeto

O projeto foi organizado de maneira modular, separando as responsabilidades entre os arquivos e classes. Essa organização facilita a manutenção, a compreensão e a evolução do código.

### Organização dos arquivos

| Arquivo / Diretório | Responsabilidade |
|---|---|
| `main.py` | Controla a execução principal do jogo, coordenando os componentes e o fluxo da partida. |
| `classes/` | Reúne as classes responsáveis pelas entidades e sistemas do jogo, como jogador, inimigos, cenário, interface e coletáveis. |
| `classes/Inimigos` | Contém a lógica e implementação dos 3 tipos de inimigos. |
| `classes/Player` | Parte responsável por carregar e definir a movimentação do personagem. |
| `classes/cenario.py` | Define o sprite e a lógica de movimentação do cenário. |
| `classes/coletaveis.py` | Responsável pela criação, movimentação e gerenciamento dos itens coletáveis. |
| `classes/game_object` | Define as variáveis constantes que serão usadas por outras classes. |
| `classes/interface.py` | Responsável pelos elementos visuais da interface e pelas informações da partida. |
| `classes/menu.py` | Sprites e configurações do menu são implementadas. |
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
| André Luiz de Moura Botelho | Desenvolvimento dos inimigos, com estados de comportamento, vida, dano, movimentação nos dois sentidos e spawn aleatório, e implementação do áudio do jogo. |
| Dominic Romanov Barreto dos Santos | Desenvolvimento da classe Colision, responsável pela detecção e gerenciamento das colisões entre o jogador, inimigos e coletáveis e a integração das diferentes classes no main.py, conectando suas funcionalidades e coordenando seu funcionamento durante a execução do jogo.|
| Yuãn Rivke Miguel da Silva | Implementou movimento, pulo, gravidade, colisões e animações do Player. Separou física, animação e combate em módulos e ajustou a área de acerto e o momento em que o ataque causa dano.|
| Leonardo Alves Ribeiro | Implementou a interface onde é exibido a quantidade de cada coletável, o cronômetro e o objetivo do jogo, também criou o menu de inicio |
| Davi Tavares Leão de Carvalho Barros | Implementou a classe responsável pelos coletáveis, desenvolvendo os itens de vida, velocidade e as letras C, I e N, além de suas representações visuais e movimentação durante a partida. |

## Conceitos da disciplina aplicados

Durante o desenvolvimento, foram utilizados conceitos estudados na disciplina, aplicados diretamente na construção das funcionalidades do jogo.

| Conceito | Aplicação no projeto |
|---|---|
| Programação Orientada a Objetos | Utilizada na organização dos elementos do jogo em classes, como `Player`, `Inimigo`, `Coletaveis`, `Cenario` e `Interface`, separando suas respectivas responsabilidades. |
| Classes e objetos | Aplicados na criação de elementos do jogo. Por exemplo, `Main` instancia dois objetos `Cenario` para criar a rolagem contínua do cenário e cria objetos `Coletaveis` para representar os itens disponíveis durante a partida. |
| Herança | Utilizada na classe `Inimigo`, que herda características de `GameObject`. As classes `Aspirador`, `Drone` e `Humanoide` herdam comportamentos comuns de `Inimigo`, permitindo reutilizar funcionalidades. |
| Polimorfismo | Aplicado nos diferentes tipos de inimigos, que compartilham métodos como `atualizar()` e `desenhar()`, mas podem apresentar comportamentos específicos, como o sistema de detecção do `Drone`. |
| Encapsulamento | Utilizado para organizar os detalhes internos das classes, separando métodos auxiliares, como `_mudar_estado()`, dos métodos utilizados para interagir com os objetos. |
| Estruturas condicionais | Utilizadas para controlar situações do jogo, como os efeitos dos coletáveis, os estados dos inimigos e as condições de vitória e derrota. |
| Estruturas de repetição | Aplicadas no laço principal do jogo (`while`), responsável por manter a execução contínua, além dos laços `for`, utilizados para atualizar e desenhar inimigos e coletáveis. |
| Listas | Utilizadas para armazenar e gerenciar os inimigos e coletáveis presentes na partida, permitindo adicionar, percorrer e remover elementos durante a execução. |
| Dicionários | Utilizados para organizar informações associadas aos coletáveis, sprites, animações e letras coletadas pelo jogador. |
| Funções e modularização | Aplicadas na divisão do código em diferentes arquivos e módulos, como `classes/`, `utils/` e `constants.py`, facilitando a organização e manutenção do projeto. |


## Desafios e lições aprendidas

### 1. Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?

O principal erro enfrentado durante o desenvolvimento foi o ajuste das hitboxes dos personagens. Em alguns momentos, a área de colisão não correspondia exatamente à posição visual dos sprites, fazendo com que determinadas colisões acontecessem de maneira inesperada. Para resolver o problema, foi necessário realizar diversos testes e ajustar as dimensões das hitboxes até alcançar um comportamento mais adequado durante as partidas.

### 2. Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?

O principal desafio foi a integração das diferentes partes do código desenvolvidas pelos integrantes da equipe. Como cada pessoa trabalhava em funcionalidades específicas, foi necessário compreender como cada parte funcionava para conseguir conectá-las e realizar os ajustes necessários. Para lidar com isso, a equipe precisou estudar o código desenvolvido pelos demais integrantes, entender suas estruturas e adaptar as implementações para que todas as partes funcionassem em conjunto.

### 3. Quais foram as lições aprendidas durante o projeto?
As nossas principais lições foram de conseguir aprofundar os conhecimentos de Programação Orientada a Objetos, colocando em prática conceitos como classes, objetos, herança e encapsulamento. Também proporcionou experiência com a biblioteca Pygame, explorando recursos como movimentação, animações e colisões.

Além disso, o projeto destacou a importância do trabalho em equipe, da comunicação e da colaboração, especialmente na integração das diferentes partes do código. Aprendemos que desenvolver um projeto em grupo exige não apenas realizar tarefas individuais, mas também compreender e integrar o trabalho dos demais integrantes. 

## Como executar o projeto

### Pré-requisitos

- Python 3.13 ou mais recente instalado.
- Biblioteca Pygame instalada.

### Instalação

Crie um ambiente virtual:

    python3.13 -m venv .venv313
    source .venv313/bin/activate

Instale a biblioteca necessária:

    pip install pygame

### Execução

Na pasta principal do projeto, execute:

    python main.py
