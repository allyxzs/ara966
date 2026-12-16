<p align="center">
  <img src="assets/demo.gif" width="820" alt="Gravador de campo na mata: carretéis girando, microfone parabólico apontado para a copa e o espectrograma sendo varrido">
</p>

<p align="center">
  <img src="assets/logo.svg" width="96" alt="Microfone parabólico sob a copa das árvores">
</p>

<h1 align="center">ARA 966 — Bioacústica</h1>

<p align="center"><em>Sons da natureza monitorados e interpretados — com a mata à mostra.</em></p>

<p align="center">
  <img src="assets/print.png" width="820" alt="Gravador de campo com carretéis e parábola ao lado do espectrograma em papel milimetrado">
</p>

> **Simulação rotulada:** a paisagem sonora é **procedural**, as espécies
> são **fictícias** (sabiá-de-vidro, perereca-lanterna, grilo-serra…) e
> nenhum áudio real é gravado ou identificado. Os índices acústicos são
> versões de brinquedo. Serve para aprender o método — como um detector
> se comporta sob chuva, vento e limiar mal escolhido —, não para
> monitorar uma mata de verdade.

O **Bioacústica** planta eventos sonoros fictícios numa grade
tempo × frequência (60 s × 7 bandas de 500 Hz a 9 kHz), soma o fundo da
mata (chuva chiando nas bandas agudas, vento roncando nas graves) e roda
um **detector de limiar** de brinquedo. Como a simulação conhece a
"verdade" plantada, ela mede o que um monitoramento real raramente sabe:
**precisão, revocação, falsos alarmes e eventos perdidos** — e mostra o
preço de baixar o limiar ou de gravar debaixo de chuva.

Também calcula três índices acústicos simplificados e rotulados:
**ACI** (complexidade: quanto a energia varia no tempo), **ADI**
(diversidade: entropia de Shannon entre bandas) e **BI** (energia da
faixa de "biofonia" acima do fundo).

## Exemplo conferido (demo determinística)

`./bin/ara966 demo` — seed 966, 60 s, limiar 0,62, chuva 0,25, vento 0,15:

```text
ARA 966 — Bioacústica (gravador de campo na mata)
SIMULAÇÃO ROTULADA: paisagem sonora procedural com espécies fictícias. Não grava nem identifica sons reais; índices são de brinquedo, para aprender o método.

params: seed=966 duracao_s=60 limiar=0.62 chuva=0.25 vento=0.15 data_referencia=2026-12-16
plantados: 67
deteccoes: 66
acertos: 64
falsos_alarmes: 2
perdidos: 3
precisao: 0.970
revocacao: 0.955
aci_brinquedo: 0.968
adi_brinquedo: 1.918
bi_brinquedo: 0.851

por espécie fictícia (plantados -> detectados):
  sabiá-de-vidro (fictício) [3200 Hz]: 9 -> 9
  perereca-lanterna (fictícia) [1800 Hz]: 18 -> 17
  grilo-serra (fictício) [5200 Hz]: 19 -> 18
  coruja-de-papel (fictícia) [700 Hz]: 4 -> 4
  cigarra-relógio (fictícia) [6800 Hz]: 17 -> 16
```

<p align="center">
  <img src="assets/grafico.svg" width="820" alt="Espectrograma tempo por frequência da demo, com círculos vermelhos nos eventos plantados">
</p>

O espectrograma acima é gerado pelo próprio código
(`./bin/ara966 grafico assets/grafico.svg`) e conferido byte a byte no CI.

## Como rodar

Só Python 3.10+ e biblioteca padrão — zero dependências, sem rede.

```sh
./bin/ara966 demo                          # a mata simulada da demo
./bin/ara966 analisar exemplo/paisagem.json  # seus parâmetros (JSON)
./bin/ara966 analisar --limiar 0.5 --chuva 0.8   # ...ou por flags
./bin/ara966 grafico assets/grafico.svg    # espectrograma SVG
./bin/ara966 serve                         # gravador web em 127.0.0.1:9660
./bin/ara966 --version
```

Ou pelos atalhos: `make demo`, `make serve`, `make test`, `make check`.

## A interface: gravador de campo

A página é o objeto: uma caixa de gravador de fita de madeira com
carretéis girando, VU de agulha, LEDs de REC/chuva/vento e o microfone
parabólico apontado para a copa. Os controles são os botões do gravador
(limiar, chuva, vento); o resultado sai em papel milimetrado, com o
espectrograma desenhado no canvas e etiquetas de papel com os números.

## API JSON local

| Rota | O que devolve |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara966", "nome": "Bioacústica", "porta": 9660, "simulacao_rotulada": true}` |
| `GET /api/demo` | análise completa da demo (grade, eventos, detecções, resumo) |
| `POST /api/analisar` | idem, com `{"seed", "duracao_s", "limiar", "chuva", "vento"}` no corpo |

## Testes

```sh
make test    # 12 testes: núcleo, determinismo, detector, servidor
make check   # testes + gráfico byte a byte + demo + exemplo
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:9660`, nada sai da
máquina, sem telemetria, sem CDN, sem microfone. A "mata" é matemática
com seed fixa.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
