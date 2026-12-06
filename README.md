<div align="center">
  <img src="static/ara306-mark.svg" alt="ARA 306" width="112" height="112" />
  <h1>ARA 306 — CountLab</h1>
  <p><strong>Combinatória e probabilidade discreta, explicadas passo a passo.</strong></p>
  <p>
    <img src="https://img.shields.io/badge/vers%C3%A3o-1.0.0-e6a9ff?style=for-the-badge" alt="Versão 1.0.0" />
    <img src="https://img.shields.io/badge/Python-3.10%2B-88f0d4?style=for-the-badge&logo=python&logoColor=11121b" alt="Python 3.10+" />
    <img src="https://img.shields.io/badge/licen%C3%A7a-MIT-c7bcff?style=for-the-badge" alt="Licença MIT" />
  </p>
</div>

## O universo das possibilidades

O ARA 306 ajuda a contar resultados e interpretar chances sem perder a lógica no caminho. Escolha uma ferramenta, informe os dados e veja a resposta exata acompanhada da fórmula e das etapas usadas.

<div align="center">
  <img src="assets/preview.svg" alt="Prévia da interface ARA 306 CountLab" width="100%" />
  <br />
  <em>Quatro ferramentas para diferentes perguntas de contagem e probabilidade.</em>
</div>

## Do problema ao resultado

<p align="center">
  <img src="assets/countlab-demo.gif" alt="Demonstração animada do cálculo de uma combinação e sua explicação" width="720" />
</p>

## Ferramentas matemáticas

| Ferramenta | O que conta | Modelo |
|---|---|---|
| **Combinações** | Grupos em que a ordem não importa | `C(n,k)` ou combinações com repetição |
| **Arranjos** | Seleções em que cada posição importa | `A(n,k)` ou `nᵏ` com repetição |
| **Permutações** | Ordenações de todos os elementos distintos | `n!` |
| **Binomial** | Chance de exatamente ou até `k` sucessos | `P(X=k) = C(n,k) · pᵏ · (1−p)ⁿ⁻ᵏ` |

### Exemplo rápido

De quantas maneiras podemos escolher 3 itens entre 10, sem considerar a ordem?

```text
C(10,3) = 10! / [3! · 7!] = 120 grupos
```

O ARA 306 também diferencia modelos sem repetição, calcula a probabilidade acumulada no modelo binomial e apresenta média e desvio padrão esperados.

## Inicie localmente

**Requisitos:** Python 3.10 ou superior.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn ara306.app:app --reload
```

Abra `http://127.0.0.1:8000` no navegador. A documentação interativa da API está em `/docs`.

### API

`POST /api/solve` recebe o tipo de operação e os parâmetros `n`, `k`, `repetition` e `p` quando aplicáveis. `GET /api/health` informa a versão ativa.

## Estrutura do projeto

```text
ara306/     aplicação FastAPI e motor de combinatória
static/     interface responsiva e identidade visual
assets/     prévia da aplicação e demonstração animada
```

## Tecnologias

**Python · FastAPI · HTML · CSS · JavaScript · SVG**

## Licença

Distribuído sob a licença MIT. Consulte [`LICENSE`](LICENSE).
