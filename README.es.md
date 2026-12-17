<p align="center"><img src="assets/demo.gif" alt="ARA 1054 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1054 logo" width="120"></p>

# ARA 1054 — Laboratorio de Residuos

**Mueve los controles, mira cómo se achica el vertedero — escenarios de residuos proyectados solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1054/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1054 simula escenarios y experimentos de residuos: a partir de la generación diaria y las tasas de reciclaje / compostaje / reutilización (con crecimiento anual opcional) proyecta, año a año, cuánto se desvía, cuánto va aún al vertedero, el vertedero evitado acumulado frente a enterrar todo y una estimación ilustrativa de CO2e.

- Controles de escenario (generación, reciclaje, compostaje, reutilización, años) con proyección en vivo
- Barras año a año de desviado × vertedero y toneladas evitadas acumuladas
- Aritmética transparente, factor ilustrativo fijo de CO2e declarado de entrada
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1054](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1054 demo
./bin/ara1054 simulate exemplo/cenario.json
./bin/ara1054 grafico assets/grafico.svg
./bin/ara1054 serve   # http://127.0.0.1:10540
make check
```

## Demo determinista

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

## Ejemplo de entrada

Consulta [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | {"ok":true,"agente":"ara1054","porta":10540} |
| GET | `/api/demo` | simulación de la demo determinista |
| POST | `/api/simulate` | simula {"generation_t_day":120,"recycling_pct":35,...} |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Proyección aritmética transparente a partir de las tasas que defines, con un factor ilustrativo fijo de CO2e (0,45 t por tonelada desviada). **No** es un pronóstico y no sustituye estadísticas oficiales de residuos, estudios de ingeniería ni licencias ambientales.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
