# 🐍 Jogo da Cobrinha - Estilo Tetris

Um jogo clássico da cobrinha implementado em Python com Pygame, com visual inspirado em Tetris.

## 📋 Requisitos

- Python 3.11+ (64-bit recommended)
- Pygame

> Observação: Pygame nem sempre fornece wheels para Python 3.14 no Windows, então o pip pode tentar compilar a partir do código-fonte e falhar. Instale e use Python 3.11 ou 3.12 para obter uma instalação confiável.

### Instalando (recomendado)

No terminal, crie um ambiente virtual com Python 3.11 ou 3.12 e instale:
```bat
cd c:/Users/PCP01/Documents/Projetos/Cobrinha
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install -U pip setuptools wheel
python -m pip install -r requirements.txt
``` 


## 🚀 Instalação

1. Instale o Pygame:
```bash
pip install -r requirements.txt
```

## 🎮 Como Jogar

Execute o jogo:
```bash
python snake_game.py
```

### Controles

- **Setas do Teclado**: Mova a cobrinha (↑ cima, ↓ baixo, ← esquerda, → direita)
- **ESPAÇO**: Reiniciar jogo (após game over)
- **ESC**: Sair do jogo

## 🎯 Objetivo

- Controle a cobrinha para comer a comida (blocos laranja)
- Cada vez que a cobrinha come, ela cresce
- Ganhe pontos: +10 pontos por comida comida
- Evite colidir com o próprio corpo
- A cobrinha passa através das paredes (wrap-around)

## ✨ Características

- ✅ Grid estilo Tetris
- ✅ Sistema de pontuação
- ✅ Indicador de tamanho da cobrinha
- ✅ Tela de Game Over
- ✅ Reinicialização fácil
- ✅ Cores e visual inspirado em Tetris clássico
- ✅ Movimento suave e responsivo

## 🎨 Cores

- Verde: Corpo da cobrinha
- Verde escuro: Cabeça da cobrinha
- Laranja: Comida
- Cinza: Grid de fundo
- Branco: Bordas e texto

## 💡 Dicas

- Tente comer o máximo de comida possível
- Cuidado para não se prender em cantos
- A velocidade é constante, então planeje seus movimentos
- Aproveite o wrap-around para escapar de situações difíceis

Divirta-se! 🎮
