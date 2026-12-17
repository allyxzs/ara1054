<p align="center"><img src="assets/demo.gif" alt="ARA 1054 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1054 logo" width="120"></p>

# ARA 1054 — Laboratório de Resíduos

**Mova os sliders, veja o aterro encolher — cenários de resíduos projetados só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1054/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1054 simula cenários e experimentos de resíduos: a partir da geração diária e das taxas de reciclagem / compostagem / reuso (com crescimento anual opcional) ele projeta, ano a ano, quanto é desviado, quanto ainda vai ao aterro, o aterro evitado acumulado versus enterrar tudo e uma estimativa ilustrativa de CO2e.

- Sliders de cenário (geração, reciclagem, compostagem, reuso, anos) com projeção ao vivo
- Barras ano a ano de desviado × aterro e toneladas evitadas acumuladas
- Aritmética transparente, fator ilustrativo fixo de CO2e declarado de cara
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código

## Interface

![ARA 1054](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python 3, só biblioteca padrão)

```bash
./bin/ara1054 demo
./bin/ara1054 simulate exemplo/cenario.json
./bin/ara1054 grafico assets/grafico.svg
./bin/ara1054 serve   # http://127.0.0.1:10540
make check
```

## Demo determinística

```text
ARA 1054 — Waste Lab (demo, 2026-12-17)
scenario 120 t/day · recycling 35% compost 20% reuse 10% · 10 years · growth 1.5%/year
- 2027 generated     43,800 t  diverted     28,470 t  landfill     15,330 t  cumulative avoided     28,470 t
- 2028 generated     44,457 t  diverted     28,897 t  landfill     15,560 t  cumulative avoided     57,367 t
- 2029 generated     45,124 t  diverted     29,331 t  landfill     15,793 t  cumulative avoided     86,698 t
- 2030 generated     45,801 t  diverted     29,770 t  landfill     16,030 t  cumulative avoided    116,468 t
- 2031 generated     46,488 t  diverted     30,217 t  landfill     16,271 t  cumulative avoided    146,685 t
- 2032 generated     47,185 t  diverted     30,670 t  landfill     16,515 t  cumulative avoided    177,355 t
- 2033 generated     47,893 t  diverted     31,130 t  landfill     16,762 t  cumulative avoided    208,486 t
- 2034 generated     48,611 t  diverted     31,597 t  landfill     17,014 t  cumulative avoided    240,083 t
- 2035 generated     49,340 t  diverted     32,071 t  landfill     17,269 t  cumulative avoided    272,154 t
- 2036 generated     50,080 t  diverted     32,552 t  landfill     17,528 t  cumulative avoided    304,706 t
total avoided 304,706 t · diversion 65% · landfill 164,073 t · est. CO2e avoided 137,118 t
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | {"ok":true,"agente":"ara1054","porta":10540} |
| GET | `/api/demo` | simulação da demo determinística |
| POST | `/api/simulate` | simula {"generation_t_day":120,"recycling_pct":35,...} |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Projeção aritmética transparente a partir das taxas que você define, com fator ilustrativo fixo de CO2e (0,45 t por tonelada desviada). **Não** é previsão e não substitui estatísticas oficiais de resíduos, estudos de engenharia nem licenciamento ambiental.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
