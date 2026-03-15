# Doomscroll Skyrim Edition

**Uma ferramenta para produtividade usando visão Computacional, que aciona o esqueleto de Skyrim a qualquer momento que fechar o olho ou baixar a cabeça para escrolar o celular**

---

## Introduction

**Doomscrolling: Skyrim Edition** É uma ferramenta para produtividade usando visão Computacional inspirado pelo **Skeleton** do meme viral no **TikTok**. Feito para computadores. Usando sua webcam, o programa rastreia o movimento do seu olho e iris em tempo real para detectar quando você esta olhando para seu celular ou acabar fechando os olhos.

---

## How it works

1. Sua camera é processada em tempo real usando o face mesh + iris tracking  
2. O programa visualiza quando você fechar seu olho ou abaixar a cabeça (sugerindo que está olhando para o telefone)
3. Se você fizer oque foi falado acima em tempo maior do que colocado no threshold:
   -  O esqueleto do Skyrim vai te atrapalhar

---

## Sytem Requirements
- Sistema Operacional: Windows e Linux usando a lib `sys`
- Python: 3.9 - 3.12. Não compativel com Python 3.13
- Permissões: Acesso a camera enquanto estiver rodando o programa.

---

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/ymarinho2025/Doomscrool.git
```

## 2. Instalar dependências
Certifique-se de que está usando **Python 3.9–3.12** no seu sistema. Não é compatível com Python 3.13.

```bash
pip install -r requirements.txt
'''

### 3. Rode o programa
```bash
python main.py
```

---

## Configuração

Você pode personalizar como o sistema se comporta editando os valores de configuração em `main.py`.

### `timer`
Tempo mínimo que o usuário deve permanecer **“olhando para baixo”** antes de o programa ser acionado. Isso funciona como um período de tolerância.
- Valores menores → ativam mais rápido  
- Valores maiores → maior tempo de tolerância antes de ativar
  
```python
timer = 2.0
'''

### `looking_down_threshold`
A posição mínima da íris necessária para considerar que o usuário está olhando para baixo.
Valor menor → mais rigoroso e exige um olhar mais direcionado para baixo  
Valor maior → mais sensível  

Ajuste `looking_down_threshold` para controlar a sensibilidade da detecção da íris.

```python
looking_down_threshold = 0.25

```

### `debounce_threshold`
O limite mínimo necessário para que o sistema saia do estado **“olhando para baixo”** antes que o programa seja reiniciado.

- Valor menor → o vídeo para mais facilmente (mais rigoroso durante a execução)  
- Valor maior → o vídeo permanece por mais tempo (mais tolerante durante a execução)

Ajuste `debounce_threshold` para controlar quanto movimento para cima dos olhos é necessário antes que o programa seja reiniciado.

```python
debounce_threshold = 0.45
```

---

License @ MIT  
