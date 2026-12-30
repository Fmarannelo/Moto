# Radares do corredor do Luis — nota de 2026-12-23

Transcrição fiel da lista que Luis mandou em 2026-12-23 às 12:05
(America/Sao_Paulo), seguida da tabela geocodificada usada pelo
Motocomputador v0.9. As coordenadas são aproximações para alerta de
proximidade (raio de 400 m), não medição do equipamento; a
sinalização da via prevalece.

## Lista do Luis (transcrição)

1. Acesso em Belo Horizonte (Avenida Amazonas
Av. Amazonas, nº 3.960 / 3.984 (bairro Prado – sentido Centro/Bairro): controlador de velocidade (60 km/h).

Atenção: nos cruzamentos da Av. Amazonas com a Av. do Contorno e com a Av. Francisco Sá (sentido Centro/Bairro), há também radares de avanço de sinal e conversão proibida.

2. Via Expressa de BH (Avenida Presidente Juscelino Kubitschek
Av. Presidente Juscelino Kubitschek, nº 4.333 (bairro Calafate): controlador de velocidade.

Av. Presidente Juscelino Kubitschek, nº 5.190 (sentido Belo Horizonte/Contagem): 60 km/h.

Av. Presidente Juscelino Kubitschek, nº 7.000 (sentido Belo Horizonte/Contagem): 60 km/h.

3. Via Expressa de Contagem (Via Expressa Francisco Cleuton Lopes
Via Expressa Francisco Cleuton Lopes, nº 509 (próximo à Estação Eldorado do Metrô – sentido Sede/Betim): 60 km/h.

Via Expressa Francisco Cleuton Lopes, nº 3.050 (sentido Betim): fiscalizador fixo de velocidade (60 km/h).

Via Expressa Francisco Cleuton Lopes, nº 9.100 (Viaduto da Rod. Dr. Renato Azeredo – sentido Betim): 60 km/h.

Via Expressa Francisco Cleuton Lopes, nº 11.180 (sentido Betim): 60 km/h.

Atenção: em 2026 houve inclusão de novos pontos de fiscalização de 80 km/h em trechos da Via Expressa em Contagem e um ponto de 60 km/h já na transição para Betim; vale observar a sinalização local ao longo do corredor.

4. BR-381 / Rodovia Fernão Dias (Betim até São Joaquim de Bicas)
BR-381, km 483,9 (Betim – sentido Sul/crescente): 80 km/h (veículos leves) / 60 km/h (pesados).

BR-381, km 493,3 (Betim – sentido Sul/crescente): 80 km/h (veículos leves) / 60 km/h (pesados).

## Pontos já cadastrados antes (multas)

- Av. Presidente Juscelino Kubitschek, nº 7.201 (pista interna, sentido
  Contagem/Belo Horizonte): 60 km/h — multa de 02/12/2026.
- Av. JK 5.190 e Via Expressa 9.100 acima também vieram de multas.

## Tabela geocodificada (v0.8, mantida na v0.9)

Fontes: geocodificador de endereços (map.geocode, 2026-12-23),
referências oficiais da TransCon Contagem (mapa de radares) e o
trajeto GPS real do Luis de 2026-12-23
(`trajeto_20261223_085138.csv`) para conferir se o ponto cai sobre a
via percorrida. "Precisão" é estimativa honesta do erro do ponto.

| Ponto | Limite | Lat | Lon | Fonte da coordenada | Precisão est. |
|---|---|---|---|---|---|
| Av. Amazonas 3960/3984, Prado, BH (Centro/Bairro) | 60 | -19.93080 | -43.97008 | Média dos dois números geocodificados (FULL_ADDRESS, relevância 100) | ±50 m |
| Av. Amazonas × Av. do Contorno (avanço de sinal/conversão) | sinal | -19.92946 | -43.95730 | Cruzamento geocodificado (relevância 95) | ±50 m |
| Av. Amazonas × Av. Francisco Sá (avanço de sinal/conversão) | sinal | -19.93002 | -43.95989 | Cruzamento geocodificado (relevância 95) | ±50 m |
| Av. JK 4333, Calafate, BH | 60 (hipótese) | -19.92419 | -43.98252 | Endereço geocodificado (relevância 99); ponto a 25 m do trajeto GPS de 23/12. Limite não informado pelo Luis nem confirmado em fonte: 60 é hipótese sinalizada no app ("JK 4333 60?") | ±50 m |
| Av. JK 5190, BH (BH/Contagem) | 60 | -19.93612 | -44.02681 | Endereço da multa geocodificado; trajeto de 23/12 passou a 83 m | ±100 m |
| Av. JK 7000, BH (BH/Contagem) | 60 | -19.93581 | -44.02620 | Endereço geocodificado (FULL_ADDRESS); trajeto passou a 77 m. Cai praticamente no mesmo ponto do 7201/5190 no geocodificador — numeração da marginal não é linear | ±150 m |
| Av. JK 7201, BH (Contagem/BH, pista interna) | 60 | -19.93577 | -44.02612 | Endereço da multa geocodificado; trajeto passou a 75 m | ±100 m |
| Via Expressa F. C. Lopes 509, Contagem (Sede/Betim, Est. Eldorado) | 60 | -19.93398 | -44.03530 | Endereço geocodificado (relevância 58); trajeto passou a 20 m, o que valida o ponto sobre a via | ±100 m |
| Via Expressa F. C. Lopes 3050, Contagem (Betim) | 60 | -19.92989 | -44.07803 | Referência TransCon "Polimix (sentido Betim)"; Polimix geocodificada no nº 3076 (relevância 98); trajeto passou a 28 m | ±100 m |
| Via Expressa F. C. Lopes 9100, Contagem (Betim, Viad. Renato Azeredo) | 60 | -19.93005 | -44.04117 | Endereço da multa geocodificado (nível rua); trajeto passou a 18 m | ±100 m |
| Via Expressa F. C. Lopes 11180, Contagem (Betim) | 60 | -19.93518 | -44.08304 | Referência TransCon do sentido BH "paralelo à Av. Adutora Várzea das Flores" + "Rua 42" no sentido Betim; ponto da Adutora geocodificado, trajeto passou a 13 m | ±200 m |
| BR-381 km 483,9, Betim (Sul/crescente) | 80 leves / 60 pesados | -19.98678 | -44.17513 | Interpolado ao longo do trajeto GPS de 23/12 a partir do Partage Shopping Betim (km 491,8 norte, itinerário de ônibus; geocodificado a 19 m do trajeto): km 483,9 fica 7,9 km ao norte dele pela via. Geocodificador não resolve km de rodovia | ±500 m |
| BR-381 km 493,3, Betim (Sul/crescente) | 80 leves / 60 pesados | -20.03263 | -44.23952 | Idem: 1,5 km ao sul do Partage (km 491,8) ao longo do trajeto GPS | ±500 m |

## Observações

- O app alerta nos dois sentidos (não filtra por sentido/rumo): um
  radar sentido Betim também avisa voltando para BH, e vice-versa.
  É proposital por enquanto — raio generoso e aviso a mais é melhor
  que silêncio — mas significa bip/vibração também no sentido sem
  fiscalização daquele ponto.
- Radares de avanço de sinal (Amazonas × Contorno e × Francisco Sá):
  só aviso visual de proximidade na placa de status, sem vibração nem
  bip de velocidade.
- Novos pontos de 80 km/h na Via Expressa de Contagem e o de 60 na
  transição para Betim, citados pelo Luis, ainda não têm endereço/km
  identificados: não foram cadastrados. Observar a sinalização local
  e, quando ele identificar os pontos, entram na tabela.
- BR-381: o limite cadastrado é 80 (veículos leves/moto); o 60 de
  pesados fica registrado aqui, não no alerta.

## Cadastrados na v0.9 (2026-12-23) — "cadastrar todos"

Apuração completa em `~/workspace/your_files/radares-rota-t100.md`,
cruzando a rota gravada (ida/volta 21/12 e ida 23/12) com BHTrans
set/2026 (atualizada 21/11/2026) e TransCon (páginas de maio/2026,
portal atualizado 21–22/12/2026). Luis decidiu cadastrar todos,
inclusive os 3 da Av. Amazonas fora da rota gravada e a JK 4333 sem
confirmação oficial. **Total no app: 26 pontos** (23 de velocidade +
3 de avanço de sinal), sentidos registrados no código, alerta sem
filtro de sentido.

| Ponto novo | Limite | Sentido | Lat | Lon | Fonte da coordenada | Precisão est. |
|---|---|---|---|---|---|---|
| Via Expressa 1095 (Canal Solução Digital) | 60 | BH | -19.93276 | -44.03623 | Geocodificação do endereço; rota a 19 m | ±100 m |
| Via Expressa 2190 (SuporteCar) | 60 | Betim | -19.92663 | -44.10816 | Geocodificação; rota a 41 m | ±150 m |
| Via Expressa 3550 (Tracbel Volvo) | 60 | Betim | -19.91903 | -44.05156 | Geocodificação; rota a 35 m | ±150 m |
| Via Expressa 4435 (Posto Shell/Wanmix) | 60 | BH | -19.91949 | -44.05751 | Geocodificação; rota a 15 m | ±150 m |
| Via Expressa 5480/5500 (Viaduto Beatriz, par) | 60 | BH e Betim | -19.92777 | -44.06912 | Local "Viaduto Beatriz" (busca de lugar, 23/12); rota a 36 m | ±150 m |
| Via Expressa 7000 (Motel Cêkisabe) | 60 | Betim | -19.93033 | -44.07871 | Geocodificação; rota a 13 m | ±100 m |
| Via Expressa 7401 (Viad. Manoel Pereira Mendes/Bernardo Monteiro) | 60 | BH | -19.93307 | -44.08073 | Local do viaduto na Rua Manoel Pereira Mendes (busca de lugar); rota a 6 m | ±150 m |
| Via Expressa 11365 (Viad. Durval Alves de Faria) | 60 | BH | -19.92683 | -44.11661 | Cruzamento da Av. Durval Alves de Faria com a Via Expressa, projetado sobre a trilha GPS de 23/12 | ±200 m ao longo da via |
| Via Expressa 12122 (Tacominas) | 60 | Betim | -19.92633 | -44.12306 | Local "Tacominas Tacógrafos", nº 12000 (busca de lugar); rota a 46 m | ±150 m |
| Via Expressa 12311 (Marmoaria São Luiz) | 60 | Contagem/Betim | -19.92359 | -44.06055 | Geocodificação; rota a 10 m | ±200 m |
| Av. JK 6585 (pista externa) | 60 | Contagem/BH | -19.93589 | -44.02637 | Geocodificação; rota a 79 m | ±100 m |
| Av. Teresa Cristina 888 e oposto | 60 | ambos | -19.91709 | -43.96571 | Geocodificação; rota a 29 m | ±50 m |
| Av. Teresa Cristina × Rua Manhumirim (avanço de sinal) | sinal | Centro/Bairro | -19.92158 | -43.97168 | Cruzamento geocodificado; rota a 54 m | ±200 m |

Alertas que continuam valendo: pontos da Av. Amazonas estão fora da
rota gravada (215–950 m), mantidos por decisão do Luis; JK 4333 não
consta na lista BHTrans set/2026, limite 60 é hipótese sinalizada;
JK 5190/5195 consta a 70 km/h na lista BHTrans, divergindo da multa
de 22/09/2026 com limite 60 — app mantém 60, conferir placa no
local. Nenhum ponto de 80 km/h na Via Expressa de Contagem consta na
lista TransCon atual; todos os pontos dela são 60.

Anti-duplicação (v0.9): um alerta por vez, o radar mais próximo
manda. Bip de 100 m uma vez por ponto/passagem, com rearmamento por
ponto ao afastar >450 m dele; pontos vizinhos a ≤200 m são marcados
juntos (aglomerado JK 5190/6585/7000/7201 bipa uma vez só) e há no
mínimo 15 s entre bips. A sirene é armada para um ponto só e desarma
ao passar dele (>250 m) se nenhum outro estiver a ≤100 m.

## Anulados na v1.2 (2026-12-23) — decisão do Luis

Na volta de 23/12/2026 ele ouviu bip/sirene no capacete, mas "muito
fora dos alvos", e mandou anular os pontos onde bipou e ele não
baixou de 60, mesmo após a ressalva de que são radares reais do
sentido dele (JK 5190 e VE 9100 já o multaram) — "Anular, garanto
que o bip foi fora". Evidência em
`~/workspace/your_files/analise-volta-moto-2026-12-23.md`. Os 8
pontos saíram do cadastro ativo do app; coordenadas preservadas
aqui para reativar fácil se ele pedir. **Restam 18 pontos ativos**
(15 de velocidade + 3 de avanço de sinal).

| Ponto anulado | Limite | Sentido | Lat | Lon | Vel. na passagem 23/12 |
|---|---|---|---|---|---|
| Av. JK 5190, BH | 60 | BH/Contagem | -19.93612 | -44.02681 | 65,9–70,7 (aglomerado JK) |
| Av. JK 7000, BH | 60 | BH/Contagem | -19.93581 | -44.02620 | idem |
| Via Expressa 509, Contagem | 60 | Sede/Betim | -19.93398 | -44.03530 | 87,6 |
| Via Expressa 9100, Contagem | 60 | Betim | -19.93005 | -44.04117 | 71,4 |
| Via Expressa 12311, Contagem | 60 | Contagem/Betim | -19.92359 | -44.06055 | 72,1 |
| Via Expressa 5480/5500 (Viaduto Beatriz, par) | 60 | BH e Betim | -19.92777 | -44.06912 | 70,4 |
| Via Expressa 11180, Contagem | 60 | Betim e BH | -19.93518 | -44.08304 | 95,1 |
| BR-381 km 483,9, Betim | 80 | Sul/crescente | -19.98678 | -44.17513 | 107,0 |

Nota: Via Expressa 7000 (Betim) **continua ativa** — o anulado é o
JK 7000. JK 6585/7201 e VE 1095 também seguem ativos.

Distâncias do alerta na v1.2 (pedido dele junto): bip duplo ao
cruzar **300 m** (antes 100 m), sirene armada a partir de 300 m até
baixar de limite−5 ou passar/afastar, beep de faixa/acima entre
300–500 m, proximidade entra a 500 m e sai a 550 m, rearmamento por
ponto ao afastar >550 m, anti-duplicação mantida. As seções acima
descrevem o banco/raios das versões anteriores (histórico).

## Base atualizada em 2026-12-23 (noite) — OSM + rumo fiscalizado

Decisão do Luis após a comparação com o OpenStreetMap
(`~/workspace/your_files/radares-osm-rota.md` e
`~/workspace/your_files/comparacao-anulados-osm-sentido.md`):
**apenas atualizar a base de dados** — nenhuma alteração de código
ou APK nesta etapa. O Motocomputador v1.2 instalado continua com o
banco anterior (18 pontos, sem filtro de sentido); esta seção é a
base de referência para a próxima versão, quando ele pedir.

O que mudou na base:

- **Reativados na coordenada OSM** (equipamento real estava
  248–313 m longe da nossa coordenada geocodificada, o "bip fora do
  alvo"): VE 509, VE 9100, VE 12311 e VE 5480/5500.
- **Coordenadas corrigidas para as do OSM** nos ativos confirmados:
  Amazonas 3960, JK 4333, VE 2190, VE 3550, VE 7000 (via par
  3050/7000), VE 7401, VE 11365, VE 12122 e Teresa Cristina 888.
- **Pares de sentido no mesmo local fundidos** num ponto só:
  509/1095, 3050/7000 e 7401/11180 (o 7401 cobre o 11180 anulado).
- **JK 4333**: OSM confirma equipamento de 60 sobre a via (nó
  3322339595); limite deixa de ser hipótese na base, embora siga
  fora da lista BHTrans. Sentido desconhecido.
- **Seguem anulados** (sem coordenada confirmada): JK 5190,
  JK 7000 e BR-381 km 483,9 — só reativar com coordenada levantada
  no local.
- **Rumo fiscalizado registrado por ponto** (graus, para filtro de
  sentido futuro): sentido oficial (TransCon/BHTrans/lista do Luis)
  cruzado com a geometria da via nas trilhas GPS de 23/12
  (ida casa→Cemig = sentido BH; volta Cemig→casa = sentido
  Betim/Sul). "ambos" = fiscaliza os dois sentidos ou sentido
  desconhecido. Filtro previsto, quando implementado: alerta só
  com rumo GPS dentro de ±60° do fiscalizado e velocidade
  >10 km/h.

### Tabela final da base (20 pontos: 17 de velocidade + 3 de sinal)

| Ponto | Limite | Sentido fiscalizado | Rumo | Lat | Lon | Fonte da coordenada |
|---|---|---|---|---|---|---|
| Av. Amazonas 3960/3984, Prado, BH | 60 | Centro/Bairro | 255° | -19.93091 | -43.97023 | OSM nó 3804259563 (20 m da anterior) |
| Av. Amazonas × Av. do Contorno | sinal | Centro/Bairro | 255° | -19.92946 | -43.95730 | Geocodificação (sem nó OSM correspondente) |
| Av. Amazonas × Av. Francisco Sá | sinal | Centro/Bairro | 255° | -19.93002 | -43.95989 | Geocodificação (sem nó OSM correspondente) |
| Av. JK 4333, Calafate, BH | 60 | desconhecido (ambos) | — | -19.92399 | -43.98251 | OSM nó 3322339595, sobre a via |
| Av. JK 6585 (pista externa) | 60 | Contagem/BH | 57° | -19.93589 | -44.02637 | Geocodificação (OSM não confirma o aglomerado JK) |
| Av. JK 7201 (pista interna) | 60 | Contagem/BH | 57° | -19.93577 | -44.02612 | Geocodificação da multa (idem) |
| Via Expressa 509/1095, Contagem | 60 | Betim e BH (par fundido; 509 reativado) | ambos | -19.93351 | -44.03537 | OSM nó 12557779977, sobre a via |
| Via Expressa 2190, Contagem | 60 | Betim | 281° | -19.92667 | -44.11010 | OSM nós 14170052026/14170016990 (ponto médio do par) |
| Via Expressa 3050/7000, Contagem | 60 | Betim e BH (par fundido) | ambos | -19.93044 | -44.07884 | OSM nó 173175668, sobre a via |
| Via Expressa 3550, Contagem | 60 | Betim | 327° | -19.91886 | -44.05180 | OSM nó 317122269, sobre a via |
| Via Expressa 4435, Contagem | 60 | BH | 51° | -19.91949 | -44.05751 | Geocodificação (sem nó OSM próprio) |
| Via Expressa 5480/5500 (Viaduto Beatriz) | 60 | BH e Betim (par; reativado) | ambos | -19.92661 | -44.06710 | OSM nó 12557270946, sobre a via |
| Via Expressa 7401/11180, Contagem | 60 | BH e Betim (par fundido; cobre o 11180) | ambos | -19.93334 | -44.08077 | OSM nó 445968838, sobre a via |
| Via Expressa 9100, Contagem | 60 | Betim (reativado) | 331° | -19.92795 | -44.04298 | OSM nó 317122212, sobre a via |
| Via Expressa 11365, Contagem | 60 | BH | 89° | -19.92687 | -44.11561 | OSM nó 12556879007, sobre a via |
| Via Expressa 12122, Contagem | 60 | Betim | 271° | -19.92657 | -44.12344 | OSM nó 13067821854, sobre a via |
| Via Expressa 12311, Contagem | 60 | Contagem/Betim (reativado) | 199° | -19.92144 | -44.05933 | OSM nó 317122633, sobre a via |
| Av. Teresa Cristina 888 e oposto | 60 | ambos | ambos | -19.91722 | -43.96528 | OSM nós 10659592787/10659592786 (ponto médio do par) |
| Av. Teresa Cristina × Rua Manhumirim | sinal | Centro/Bairro | 242° | -19.92158 | -43.97168 | Geocodificação (sem nó OSM correspondente) |
| BR-381 km 493,3, Betim | 80 leves / 60 pesados | Sul/crescente | 238° | -20.03263 | -44.23952 | Interpolado na trilha GPS (OSM sem nó ali) |

Anulados que permanecem fora da base ativa: JK 5190
(-19.93612,-44.02681, BH/Contagem, rumo da volta ~237°), JK 7000
(-19.93581,-44.02620, BH/Contagem, ~237°) e BR-381 km 483,9
(-19.98678,-44.17513, Sul/crescente, ~238°) — coordenadas e rumos
preservados para reativar com levantamento no local.

Candidatos OSM ainda **não** cadastrados na base (aguardando
conferência de sinalização/lista oficial e decisão do Luis): quatro
pontos de 80 km/h na Av. JK (km 37,2/38,5/39,0/40,4 da ida),
sequência de câmeras 40–80 em Betim/BR-381 (km 18,6–22,7), VE
km 26,1 e 27,4 (60), JK km 35,9 (60) e Teresa Cristina km 42,9
(60) — detalhes em `radares-osm-rota.md`. Nós `fake=yes` fora.

**Atualização v1.3 (2026-12-23, noite):** Luis aprovou ("Ok, alterar
o que precisar") e esta base entrou no Motocomputador v1.3, com
filtro de sentido (±60° do rumo fiscalizado, velocidade >10 km/h;
ambos/desconhecido sempre alerta), sons contrabaixo Mi grave +
sirene rápida com voz "Danger! DANGER!" e nota de suavidade.

## Auditoria da ida de 2026-12-28 e v1.4

Primeiro trajeto com a v1.3 (`trajeto_20261228_082523.csv`, ida
casa→Cemig). Luis relatou: onde não diminuiu não é radar no sentido
dele; alguns radares não foram avisados e houve avisos sem radar;
dinâmica de som e aproximação ótimas (sons e bip a 300 m mantidos);
suspeita de radar do lado contrário — confirmada em parte.

| Caso | Ponto | Dist. mín. | Vel. | Rumo fiscalizado vs GPS | Leitura |
|---|---|---|---|---|---|
| Falso alerta | JK 6585 / JK 7201 (aglomerado) | 79 / 76 m | 94 km/h, sem diminuir | 57° vs ~57° | Ponto lateral, outra pista: sentido certo, via errada |
| Sem aviso, diminuiu | Via Expressa 9100 | 16 m | 49 km/h | Betim 331° vs 151° | Provável fiscalização também no sentido BH |
| Sem aviso, diminuiu | Via Expressa 3550 | 30 m | 61 km/h | Betim 327° vs 134° | Idem |
| Sem aviso, diminuiu | Via Expressa 12122 | 14 m | 57 km/h | Betim 271° vs 91° | Idem |
| Sem aviso, diminuiu | Via Expressa 2190 | 8 m | 13 km/h (trânsito) | Betim 281° vs 105° | Idem (evidência mais fraca: trânsito) |
| Sem aviso, diminuiu | Via Expressa 12311 | 1 m | 52 km/h | 199° vs 18° | Rumo fiscalizado errado: é BH (18°) |
| Correto sem aviso | BR-381 km 493,3 | 7 m | 117 km/h | Sul 238° vs 58° | Fiscaliza só o sentido contrário; mantido |
| Corretos com aviso | VE 11365, 7401/11180, 3050/7000, 5480/5500, 4435, 509/1095, JK 4333, Teresa Cristina 888 | — | diminuiu | — | Sem mudança |

### Mudanças na v1.4

1. **Filtro lateral (cross-track)**: só alerta se a distância
   lateral estimada da trajetória ao ponto,
   `d·|sin(rumoGPS − rumoAtéPonto)|`, for ≤ 45 m. Sem rumo ou a
   ≤10 km/h não bloqueia. Em curva o bip pode atrasar até o rumo
   alinhar com o ponto (ver simulação).
2. **Rumos corrigidos**: VE 9100, 3550, 12122 e 2190 passam a
   "ambos" (rumo −1, exibido "ambos*") como hipótese baseada na
   desaceleração de 28/12 sem aviso — confirmar com sinalização/
   lista oficial; VE 12311 rumo 199° → 18° (sentido BH).
   BR-381 km 493,3 inalterado.
3. **CSV**: evento de bip/sirene passa a registrar o nome do radar
   (`bip_radar_300m:Via_Expressa_9100`, `sirene_on:...`) e entram
   as colunas `nome_radar_proximo` e `lateral_radar_m` no fim,
   sem quebrar as existentes.

### Simulação offline (`simulacao_v14.py`)

Replica a lógica de bip (300 m, uma vez por passagem, aglomerado
≤200 m, rearmamento >550 m, mínimo 15 s). Nos CSVs de 23/12, sem
coluna de rumo, o rumo foi derivado das posições GPS (janela ~30 m).

| Trajeto | Bips v1.3 | Bips v1.4 | Diferença |
|---|---|---|---|
| Ida 28/12/2026 | 9 | 13 | Sai o falso JK 6585; entram VE 12122, 2190, 12311, 3550 e 9100 |
| Ida 23/12/2026 | 9 | 13 | Idem: sai JK 6585, entram os mesmos cinco |
| Volta 23/12/2026 | 12 | 10 | Saem JK 4333 (178 m laterais, pista contrária) e VE 12311 (agora só BH); nenhum radar do sentido Betim perdido |

Ressalva da simulação: com o filtro lateral contínuo, vários bips
legítimos atrasam dos ~290 m para 140–260 m do ponto, porque em
curva a lateral instantânea passa de 45 m até o rumo alinhar. O
alerta continua chegando antes do ponto, mas a antecedência de
300 m aprovada pelo Luis encolhe nesses trechos — observar no
próximo trajeto e, se incomodar, refinar (ex.: lateral mínima da
aproximação) numa v1.5.

## Auditoria pelo comportamento — 2026-12-28 (noite)

Luis pediu cruzar as freadas dele com as informações, sempre no
sentido do trânsito, pesando mais o comportamento ("onde não
diminui não é radar"; ele reduz deliberadamente para evidenciar
radares não marcados). Cruzados ida/volta de 23/12 e ida/volta
parcial de 28/12 com a base de 20 pontos e com nós
`highway=speed_camera` do OpenStreetMap no corredor (Overpass,
28/12, `fake=yes` fora). Relatório completo:
`~/workspace/your_files/radares-comportamento-2026-12-28.md`.
**Nada cadastrado no app nesta etapa** — proposta aguardando
decisão do Luis para a v1.5.

Candidatos novos com redução repetida e nó OSM:
- VE km 21,3 da volta, nó 12556907917 (-19.931759,-44.095328),
  60, só Betim (ida passa a 98/113). É o ponto evidenciado por ele.
- JK -19.9317,-43.9939, ambos, nós OSM de 60 e 80 conflitantes;
  comportamento de 60 nas 4 passagens.
- JK -19.9329,-44.0198, ambos, idem conflito 60/80, comportamento 60.
- JK -19.936845,-44.031268 (nó 12407885355), 60, ambos.
- VE -19.926902,-44.105868 (nó 12556870854), 60, provável ambos.
- Sequência Betim/BR-381 urbana: -19.9414,-44.1471;
  -19.9296,-44.1377; -19.9508,-44.1522, 60, ambos.
- Teresa Cristina -19.922752,-43.973954 (nó 10659634926), 60,
  só Betim.

Correções de sentido propostas: VE 509/1095 só BH; VE 7401/11180
só BH; VE 3050/7000 só Betim (ida BH não reduz: 73/69); JK 4333
só BH. Desativar JK 6585/7201 (lateral 70–79 m, sem redução em
nenhum sentido; registro preservado). Confirmados ambos pelo
comportamento: VE 9100, 3550, 5480/5500, 12122, Teresa Cristina
888 (2190 ambos com trânsito). VE 12311 reduz nos dois sentidos,
mas a volta confunde com 4435/3550 vizinhos — manter só BH como
hipótese. Nós OSM de 80 na JK (-19.932838,-44.008509 e
-19.934788,-44.004416) refutados pelo comportamento (atravessa a
84–113 sem reduzir): não cadastrar.

## Relato de campo 2026-12-28 noite (volta, após o fim do CSV)
Luis: na Via Expressa próximo ao bairro Tropical são 3 radares, só apitou no último. Metros depois do Hospital Mater Dei tem um que não apitou; na sequência, chegando no Alterosa, antes da rotatória, tem um de 60 sem apitar. Incorporar na v1.5 cruzando com candidatos da auditoria por comportamento e lista oficial, sempre por sentido (volta = sentido Betim/casa).
- Relato 2026-12-28 noite: na BR-381, um radar de 80 saindo da Via Expressa; outro de 80 próximo à entrada para a Av. Bandeirantes em Betim. Conferir/cadastrar na v1.5 por sentido e comportamento.

## Cruzamento relato x reduções — 2026-12-28 noite
Correção do Luis: todos os pontos relatados estão no trecho gravado da volta de 28/12 (`trajeto_20261228_171003.csv`, 36 km); nenhum é "após o fim da gravação".
- **Tropical (VE, Contagem)**: Parque Tropical geocodificado em -19.92435,-44.11038, ao lado da VE 2190. Trecho sentido Betim tem 3 pontos com redução na volta 28: candidato km 21,3 (-19.931759,-44.095328, 90→56→95, sem bip, fora da base), VE 2190 (trânsito, bip registrado 17:40:40) e VE 12122 (108→52→82, bip 17:42:09). Reduções batem nos três; o furo de bip é o candidato km 21,3.
- **Mater Dei**: hospital em -19.94074,-44.14706 (Via Expressa 15500, Betim), praticamente sobre o candidato da auditoria -19.9414,-44.1471. Volta 28: 69→55→69 a 12 m do ponto, sem bip (fora da base). Volta 23: 58→54→65; idas reduzem também (64→51, 75→52). Bate com redução, ambos os sentidos.
- **Alterosa, antes da rotatória**: candidato -19.9508,-44.1522. Volta 28: 88→51→58 a 5 m, sem bip. Volta 23: 70→53→60. Idas sem redução (72→71, 87→86): só sentido Betim/casa. Bate.
- **BR-381, 80 saindo da Via Expressa**: sem assinatura de 80 no trecho de saída nas voltas (volta 28 km 30,6–32,6 a 94–115; volta 23 a 105–148) nem nas idas. Não bate com redução registrada — ou o ponto fica onde ele ainda está acelerando da curva, ou a redução dele ali é para ~85-90 e não aparece como patamar. Confirmar posição exata com ele.
- **BR-381, 80 perto da entrada da Av. Bandeirantes (Betim)**: volta 28 km 33,1, -19.9666,-44.1789, redução 105→84→103, sem bip. Bate com assinatura de 80. Nas outras passagens o traçado não passou por ali (volta 23 seguiu pela BR-381 principal, 2,2 km do marco geocodificado; idas idem) — sem dados de repetição ainda.
- Precisão de Luis 2026-12-28: o radar de 80 "saindo da Via Expressa" fica logo antes da bifurcação para o Contorno de Betim. Amarrar coordenada nesse ponto para a v1.5; redução dele ali é leve/sem patamar nas gravações até aqui.
- Relato 2026-12-28: após cruzar com a Av. João César de Oliveira, passando o radar de 60 em frente ao Posto Ipiranga (VE 1235, sentido Betim na lista oficial), a pista sobe e, em frente a um futuro terminal de ônibus, há outro radar de 60. Conferir redução/coordenada para a v1.5.

## Base v1.5 (2026-12-28 noite, aprovada por Luis: "Pode gerar o da moto")
30 pontos ativos: 27 de velocidade + 3 de sinal. Novos: Teresa Cristina novo (só Betim 256°), JK novo 1/2/3 (ambos, 60 pelo comportamento), VE Tropical km21,3 (só Betim 306°), VE novo km22 (ambos), VE 1235 Ipiranga (Betim 257°), VE futuro terminal (Betim 257°, posição aproximada km 26,9 da volta), Mater Dei (ambos), Alterosa (só casa 207°), BR-381 Contorno Betim 80 (casa 226°, relato, sem assinatura), BR-381 Bandeirantes 80 (casa 220°). Sentidos corrigidos: VE 509/1095 só BH (146°), VE 7401 só BH (25°), VE 3050/7000 só Betim (220°), JK 4333 só BH (88°). Desativados JK 6585/7201 (registro preservado acima). Lateral mínima da aproximação (corte 45 m mantido).
Simulação `simulacao_v15.py` v1.4→v1.5: ida 23/12 13→17, volta 23/12 10→19, ida 28/12 13→17, volta 28/12 9→19. Nas idas sai o bip indevido da 3050/7000 e entram Mater Dei, VE km22 e os 3 da JK; nas voltas saem 509 e 7401 e entram Teresa Cristina novo, JK 1/2/3, Tropical, km22, Ipiranga, futuro terminal, Mater Dei, Alterosa, Contorno (e Bandeirantes na volta 28). Silêncio no sentido contrário nos pontos corrigidos/novos direcionais. Bips em geral a 270–300 m; alguns em curva a 140–220 m (4435/12311/7401 na ida).

## Ida 2026-12-30 com v1.5 (primeira ida com base nova)
CSV `trajeto_20261230_074618.csv`, 07h46–08h30, 46,58 km, média em movimento 73,5 km/h, máxima 132,2, nota 8,09. **17 bips, exatamente os esperados na simulação.** Três novos da JK apitaram (271/289/298 m) com redução (88→55, 96→58, 106→65). Silêncio correto: VE 3050/7000 (passou a 89 sem diminuir), Tropical (107), Teresa Cristina novo (80), Alterosa (85), futuro terminal (101), BR-381 km 493,3 (109). Furo: **VE 1235 Ipiranga** — reduziu 103→56→99 na ida sem bip (cadastrado só Betim; comportamento indica ambos/par). Ressalvas: VE novo km22 bipou a 202 m mas atravessou a 96 e só reduziu depois do ponto (64 a ~317 m além) — coordenada possivelmente adiantada ou sentido a rever; VE 9100 bipou a 299 m, passagem a 85 sem patamar de 60 (idas anteriores reduziram); VE 4435 bip tardio a 139 m (aglomerado com 12311) e passagem a 73 acelerando. Falta validar volta: 19 bips esperados, silêncio 509/7401, novos do sentido casa.

## REAUDITORIA da ida 2026-12-30 pelo critério do Luis (correção)
Luis corrigiu a auditoria acima: "Onde não reduzi não era radar. Tivemos muitos alarmes falsos nesse trecho e pelo menos 2 radares ignorados" e "Ainda existe uma confusão frequente de marcação de radar que só existe na pista contrária". **A auditoria anterior superestimou os acertos**: contou 17 bips como certos por bater com a simulação, sem exigir assinatura de redução em cada um. Refeita bip a bip com perfil inteiro (antes/patamar/depois), cruzando idas/voltas de 23 e 28/12 para classificar sentido:

**Placar corrigido: 10 certos, 3 falsos, 4 contaminados/sem assinatura limpa, 3 ignorados.**

Certos (queda + patamar ~60 + reaceleração): Mater Dei (99→50→85), VE 11365 (105→56→89), VE 7401 (104→51→84), VE 5480/5500 (93→54→90), VE 12311 (96→52→73), VE 3550 (92→54→74), VE 509/1095 (90→53→84), JK novo 3 (89→55→76), JK novo 2 (109→58→89), JK novo 1 (106→65, mín. 54 logo após →93).

Falsos, classificados:
1. **VE novo km22 — pista contrária (sentido errado na base).** Cadastrado "ambos"; ida atravessou a 97 km/h sem patamar (idas 23/28: 70/77, também sem assinatura no ponto), voltas reduzem (53/59). Só fiscaliza sentido Betim/casa. Correção: "ambos" → só Betim.
2. **VE 9100 — outro motivo, não é pista contrária.** Ida hoje a 84 sem patamar de 60 (mín. 69 a +170 m), mas idas 23/28 reduziram no ponto (60/49) e voltas também (32/47): fiscaliza os dois sentidos; hoje ele simplesmente não reduziu. Manter "ambos", monitorar.
3. **VE 4435 — outro motivo: duplicidade de aglomerado.** Ida hoje a 73 acelerando, saindo da redução do 12311 (52 a ~300 m antes); idas anteriores 62/65 no ponto, oficial sentido BH, volta passa a 69–74 m laterais (outra pista). Manter só BH; suprimir bip quando o 12311 acabou de alertar no mesmo aglomerado.

Contaminados (bip sem assinatura limpa, não contam como certo nem como falso de sentido): VE 12122 (parada de trânsito antes, passagem a 74; voltas com assinatura 53/54 — manter ambos), VE 2190 (parado no ponto, 9 km/h; trânsito nas idas — manter ambos), JK 4333 (já vinha a ~60 no urbano, passagem 56, sem queda; volta a 177 m laterais confirma só BH — manter), Teresa Cristina 888 (passagem 49 com trânsito, mín. 14 logo após — manter ambos).

Ignorados (assinatura sem bip):
1. **VE 1235 Ipiranga**: 103→57→99 na ida; idas 23/28 idem (53/52), voltas 53/61. Cadastrado só Betim → corrigir para **ambos**.
2. **Ponto antes do Alterosa, sentido BH**: mín. 50 km/h em -19.953853,-44.150884 (km 19,26 da ida, ~400 m antes do Alterosa cadastrado), repetido nas idas (47/53/50); no Alterosa cadastrado a ida passa a 73/88/85 sem reduzir e a volta reduz (53/51). São dois equipamentos/par deslocado por pista: cadastrar o ponto da ida sentido BH nessa coordenada e manter o Alterosa só casa.
3. **JK km 41,3 da ida** (-19.926888,-43.987858): 95→45→65 sem bip; idas 23/28 idem (51/27), voltas passagem 49–54. Candidato novo na JK, provável ambos; o bip do JK 4333 vem ~700 m depois. **Decisão de Luis em 2026-12-30: NÃO inserir** (ver seção própria no fim deste arquivo) — fora da lista da v1.6 e do KMZ/KML; não voltar a propor.

Padrão confirmado pelo Luis: a base marca "ambos" onde só fiscaliza um sentido (km22; antes 509/7401/3050). Proposta para próxima versão: km22 só Betim; Ipiranga ambos; novo ponto Alterosa-ida sentido BH; supressão de aglomerado 12311/4435; 9100/12122/2190/4333/888 sem mudança de sentido. (O candidato JK km41,3, proposto aqui originalmente, foi vetado por Luis em 2026-12-30 — não inserir.) Nada alterado no app nesta reauditória.

## Ponto inserido por Luis em 2026-12-30 — aguardando validação

Luis mandou em 2026-12-30: "INserir radar, sentido BH:
20° 2'18.40"S; 44°15'11.60"O Limite 110".

- **Coordenada decimal: -20.0384444, -44.2532222**
  (DMS original: 20°2'18.40"S, 44°15'11.60"O).
- **Limite: 110 km/h. Sentido fiscalizado: BH** (norte/nordeste;
  rumo GPS nas idas gravadas ~84° nesse trecho).
- **Onde cai:** sobre a BR-381 / Rodovia Fernão Dias em Betim
  (Regional Citrolândia / São Marcos, pelo OpenStreetMap),
  ~1,57 km a sudoeste do ponto BR-381 km 493,3 da base — ou seja,
  aproximadamente km 494,9 da rodovia (estimativa a partir do
  km 493,3 interpolado, não é placa de km confirmada). Limite 110
  é coerente com trecho de rodovia da Fernão Dias.
- **Sobre a rota gravada:** sim. Distância ao traçado mais próximo:
  ida 30/12 a 2 m (km 3,09 da ida, passagem a ~90 km/h), ida 23/12
  a 4 m (~104 km/h), ida 28/12 a 10 m (~93 km/h); volta 23/12 passa
  a 12 m na pista contrária (~84 km/h). Volta parcial de 28/12 não
  chegou até aqui (parou antes da BR-381).
- **Estado:** inserido por Luis, aguardando validação pelo
  comportamento na próxima ida (redução/patamar perto de 110 no
  sentido BH; silêncio esperado na volta). **Não entra no app ainda**
  — vai junto das correções da próxima versão (v1.6) quando Luis
  mandar gerar. Incluído no KMZ/KML de validação em pasta própria
  "Inserido por Luis (30/12)".

## Pontos inseridos por Luis em 2026-12-30 — sequência sentido BH (11 pontos)

Luis mandou em sequência, validando no Google Earth, 11 radares
sentido BH na Via Expressa (Betim → Contagem). Só o primeiro veio
com limite declarado (60); os demais ficam com **60 presumido pelo
trecho, a confirmar**. Todos caem sobre a rota gravada (ida 30/12 a
2–15 m; volta 28/12 a 13–31 m, pista contrária) e a velocidade dele
na passagem nas idas confirma redução/patamar perto de 60, salvo
onde o trânsito contaminou. **Não entram no app ainda** — vão junto
das correções da v1.6 quando Luis mandar gerar. Incluídos no
KMZ/KML de validação na pasta roxa "Inserido por Luis (30/12)"
(12 pontos com o BR-381 110).

| # | Ponto (identificação) | Lat | Lon | DMS original | Vel. ida 30/12 | Relação com a base |
|---|---|---|---|---|---|---|
| 1 | VE Alterosa-ida, Betim | -19.9538417 | -44.1509028 | 19°57'13.83"S; 44°9'3.25"O | 50 (98→50→99) | Duplicado do ponto azul da reauditória (2 m) — coordenada do Luis confirma o local; limite 60 declarado |
| 2 | VE Mater Dei, Betim | -19.9414083 | -44.1469917 | 19°56'29.07"S; 44°8'49.17"O | 50 (112→50→94) | Duplicado do Mater Dei (11 m) |
| 3 | VE 1235 Posto Ipiranga, Betim | -19.9298111 | -44.1375278 | 19°55'47.32"S; 44°8'15.10"O | 57 (103→54→101) | Duplicado do 1235 (24 m); confirma sentido BH também → ambos |
| 4 | VE novo ~12122 sentido BH, Contagem | -19.9268194 | -44.1252861 | 19°55'36.55"S; 44°7'31.03"O | 14 (trânsito; ida 23/12: 52) | **Novo**: 195 m antes do VE 12122 da base; provável equipamento da pista BH, par deslocado |
| 5 | VE 11365, Contagem | -19.9269139 | -44.1156278 | 19°55'36.89"S; 44°6'56.26"O | 56 (108→53→98) | Duplicado do 11365 (5 m) |
| 6 | VE 2190, Contagem | -19.9267778 | -44.1101472 | 19°55'36.40"S; 44°6'36.53"O | 9 (trânsito; ida 23/12: 46) | Duplicado do 2190 (13 m) |
| 7 | VE 7401/11180, Contagem | -19.9332778 | -44.0807111 | 19°55'59.80"S; 44°4'50.56"O | 51 (104→51→90) | Duplicado do 7401/11180 (9 m) |
| 8 | VE 5480/5500 Viaduto Beatriz, Contagem | -19.9267000 | -44.0671583 | 19°55'36.12"S; 44°4'1.77"O | 55 (93→54→96) | Duplicado do 5480/5500 (12 m) |
| 9 | VE 12311, Contagem | -19.9214583 | -44.0592750 | 19°55'17.25"S; 44°3'33.39"O | 52 (96→52→81) | Duplicado do 12311 (6 m) |
| 10 | VE novo entre 3550 e 9100, Contagem | -19.9216306 | -44.0495556 | 19°55'17.87"S; 44°2'58.40"O | 18 (trânsito; ida 28/12: 52) | **Novo**: mais próximo da base é o VE 3550, a 387 m (km 33,21 da ida) |
| 11 | VE 509/1095, Contagem | -19.9333639 | -44.0355583 | 19°56'0.11"S; 44°2'8.01"O | 55 (91→52→89) | Duplicado do 509/1095 (26 m) |

Leitura: 9 dos 11 confirmam com coordenada precisa pontos já na
base (inclusive o Alterosa-ida e o Ipiranga sentido BH da
reauditória); 2 são novos para a v1.6 — o par BH do 12122 (#4) e o
ponto entre 3550 e 9100 (#10), este com assinatura contaminada por
trânsito nas idas de 23 e 30/12 e passagem a 52 na ida de 28/12.

## Regra de remodelação e lista pronta para a v1.6 — 2026-12-30

Luis instruiu: "So criar nova versão quando eu pedir. Ainda tenho
mais pontos a inserir. Pontos ja existentes, próximos aos que pedi
para lançar, remodelar para os que eu mandei".

**Regra registrada:** onde uma coordenada inserida por Luis
corresponde a um ponto já existente na base, a coordenada dele
passa a ser a oficial daquele ponto — remodelar o ponto existente,
sem duplicar alfinete/registro, mantendo o histórico da coordenada
anterior. Ponto sem correspondente entra como ponto novo. **App:
nenhuma nova versão até Luis pedir** (ele ainda tem mais pontos a
inserir); por ora só base e KMZ/KML de validação.

### 9 pontos remodelados para a coordenada de Luis (30/12)

| Ponto | Coordenada anterior da base | Coordenada oficial (Luis) | DMS de Luis | Desloc. |
|---|---|---|---|---|
| VE Alterosa-ida (só BH, 60) | -19.953853, -44.150884 | -19.9538417, -44.1509028 | 19°57'13.83"S; 44°9'3.25"O | ~2 m |
| Mater Dei (ambos, 60 presumido) | -19.9414, -44.1471 | -19.9414083, -44.1469917 | 19°56'29.07"S; 44°8'49.17"O | ~11 m |
| VE 1235 Posto Ipiranga (ambos, 60 presumido) | -19.929639, -44.137674 | -19.9298111, -44.1375278 | 19°55'47.32"S; 44°8'15.10"O | ~24 m |
| VE 11365 (só BH, 60 presumido) | -19.92687, -44.11561 | -19.9269139, -44.1156278 | 19°55'36.89"S; 44°6'56.26"O | ~5 m |
| VE 2190 (ambos, 60 presumido) | -19.92667, -44.1101 | -19.9267778, -44.1101472 | 19°55'36.40"S; 44°6'36.53"O | ~13 m |
| VE 7401/11180 (só BH, 60 presumido) | -19.93334, -44.08077 | -19.9332778, -44.0807111 | 19°55'59.80"S; 44°4'50.56"O | ~9 m |
| VE 5480/5500 Viaduto Beatriz (ambos, 60 presumido) | -19.92661, -44.0671 | -19.9267000, -44.0671583 | 19°55'36.12"S; 44°4'1.77"O | ~12 m |
| VE 12311 (só BH, 60 presumido) | -19.92144, -44.05933 | -19.9214583, -44.0592750 | 19°55'17.25"S; 44°3'33.39"O | ~6 m |
| VE 509/1095 (só BH, 60 presumido) | -19.93351, -44.03537 | -19.9333639, -44.0355583 | 19°56'0.11"S; 44°2'8.01"O | ~26 m |

KMZ/KML de validação regenerados já remodelados: os 9 alfinetes
roxos duplicados saíram, os pontos existentes foram movidos para a
coordenada de Luis e marcados "Coordenada de Luis" na descrição
(com a coordenada anterior). Restam na pasta roxa só os 3 pontos
novos: BR-381 ~km 494,9 (110, sentido BH), VE novo ~12122 sentido
BH e VE novo entre 3550 e 9100. Contagem final: 37 alfinetes de
radar + 2 traçados = 39 placemarks.

### Lista pronta para a futura v1.6 (só registrar; gerar quando Luis pedir)

1. Coordenadas remodeladas dos 9 pontos acima (coordenada de Luis
   oficial).
2. Pontos novos de Luis: BR-381 ~km 494,9, 110, sentido BH
   (-20.0384444, -44.2532222); VE novo ~12122 sentido BH, 60
   presumido (-19.9268194, -44.1252861, par deslocado do 12122);
   VE novo entre 3550 e 9100 sentido BH, 60 presumido
   (-19.9216306, -44.0495556).
3. VE novo km22: "ambos" → só Betim/casa (falso na ida de 30/12,
   pista contrária).
4. VE 1235 Posto Ipiranga: só Betim → ambos (coordenada já
   remodelada para a de Luis).
5. Cadastrar VE Alterosa-ida sentido BH, 60 (coordenada de Luis;
   manter Alterosa só casa).
6. Supressão de bip duplicado no aglomerado 12311/4435 (não bipar
   o 4435 logo após o alerta do 12311).
7. Sem mudança de sentido: VE 9100 ambos (monitorar), 12122, 2190,
   JK 4333 só BH, Teresa Cristina 888 ambos.

## Ponto inserido por Luis em 2026-12-30 (10h38) — remodela o JK novo 3

Luis mandou: "INserir radar, sentido BH: 19°56'12.88"S;
44°1'52.81"O" (limite não declarado; **60 presumido pelo trecho**,
a confirmar).

- **Coordenada decimal: -19.9369111, -44.0313361** (DMS original
  acima).
- **Onde cai:** Av. Presidente Juscelino Kubitschek (trecho
  Teresa Cristina/JK, divisa Contagem/BH), sobre a rota gravada —
  ida de 30/12 a **12 m** do ponto (km 35,88 da ida).
- **Duplicado/remodelação:** coincide com o **JK novo 3** da base
  (-19.936845, -44.031268, a ~10 m). Pela regra de Luis, o ponto
  existente foi **remodelado para a coordenada dele**, sem duplicar
  alfinete/registro; coordenada anterior preservada aqui. É o 10º
  ponto remodelado e entra no item 1 da lista pronta para a v1.6.
- **Sentido:** lançamento dele sentido BH confirma a pista BH;
  mantido **ambos** na base, pois o comportamento anterior do
  JK novo 3 indica redução também na volta.
- **Comportamento na ida de 30/12:** assinatura limpa —
  **89 → 55 → 76 km/h** (bip a 271 m na v1.5), passagem a 55 km/h
  no ponto, patamar de 60.
- KMZ/KML de validação regenerados já remodelados (37 alfinetes de
  radar + 2 traçados = 39 placemarks; pasta roxa segue com os 3
  pontos novos). **Nenhuma nova versão do app** — Luis ainda tem
  mais pontos a inserir e só gera versão quando pedir.

## Ponto inserido por Luis em 2026-12-30 (10h41) — remodela o JK novo 2, só BH

Luis mandou: "INserir radar, sentido BH: 19°55'58.34"S;
44°1'11.31"O - Obs, ele não está em ambos sentidos" (limite não
declarado; **60 presumido pelo trecho**, a confirmar).

- **Coordenada decimal: -19.9328722, -44.0198083** (DMS original
  acima).
- **Onde cai:** Av. Presidente Juscelino Kubitschek (trecho
  Teresa Cristina/JK, Contagem), sobre a rota gravada — ida de
  30/12 a **15 m** do ponto (km 37,24 da ida).
- **Duplicado/remodelação:** coincide com o **JK novo 2** da base
  (-19.9329, -44.0198, a ~3 m). Pela regra de Luis, o ponto
  existente foi **remodelado para a coordenada dele**, sem duplicar
  alfinete/registro; coordenada anterior preservada aqui. É o 11º
  ponto remodelado e entra no item 1 da lista pronta para a v1.6.
- **Sentido corrigido: "ambos" → só BH**, pela observação explícita
  de Luis ("ele não está em ambos sentidos"). Silêncio esperado na
  volta neste ponto. Ressalva registrada: nas voltas gravadas ele
  também reduz na altura do ponto (28/12: 95→55→100 a 22 m;
  23/12: 85→57→81 a 21 m) — pela observação dele, essa redução da
  volta não é deste equipamento, provável outro ponto da pista
  contrária ainda a lançar; **não marcar ambos**.
- **Comportamento na ida de 30/12:** assinatura limpa —
  **109 → 58 → 89 km/h** (bip a 289 m na v1.5), passagem a
  58 km/h no ponto, patamar de 60. Idas 28/12 e 23/12 idem
  (97→57→97; 84→52→91).
- KMZ/KML de validação regenerados já remodelados, com o JK novo 2
  renomeado "só BH" (37 alfinetes de radar + 2 traçados = 39
  placemarks; pasta roxa segue com os 3 pontos novos). **Nenhuma
  nova versão do app** — Luis ainda tem mais pontos a inserir e só
  gera versão quando pedir. Para a futura v1.6: JK novo 2 com a
  coordenada de Luis e sentido só BH (some o bip da volta neste
  ponto; se a redução da volta persistir sem bip, é o ponto da
  pista contrária a lançar).

## Ponto inserido por Luis em 2026-12-30 (10h43) — remodela o JK novo 1

Luis mandou: "INserir radar, sentido BH: 19°55'54.36"S;
43°59'37.84"O" (limite não declarado; **60 presumido pelo trecho**,
a confirmar).

- **Coordenada decimal: -19.9317667, -43.9938444** (DMS original
  acima).
- **Onde cai:** Av. Presidente Juscelino Kubitschek (trecho
  Teresa Cristina/JK, BH), sobre a rota gravada — ida de 30/12 a
  **15 m** do ponto (km 40,42 da ida).
- **Duplicado/remodelação:** coincide com o **JK novo 1** da base
  (-19.9317, -43.9939, a ~9 m). Pela regra de Luis, o ponto
  existente foi **remodelado para a coordenada dele**, sem duplicar
  alfinete/registro; coordenada anterior preservada aqui. É o 12º
  ponto remodelado e entra no item 1 da lista pronta para a v1.6.
- **Sentido:** lançamento dele sentido BH confirma a pista BH;
  mantido **ambos** na base, pois nas voltas gravadas ele também
  reduz na altura do ponto (23/12: 89→58; 28/12: 91→54, a 22–25 m
  na pista contrária) — sem observação de Luis em contrário neste
  lançamento.
- **Comportamento na ida de 30/12:** assinatura limpa —
  **106 → 65 → 93 km/h** (bip a 298 m na v1.5), passagem a
  65 km/h no ponto e mínimo de 54 logo após, patamar de 60.
  Idas 28/12 e 23/12 idem (102→58→92; 96→53→85).
- KMZ/KML de validação regenerados já remodelados (37 alfinetes de
  radar + 2 traçados = 39 placemarks; pasta roxa segue com os 3
  pontos novos). **Nenhuma nova versão do app** — Luis ainda tem
  mais pontos a inserir e só gera versão quando pedir.

## Decisão de Luis em 2026-12-30 — NÃO inserir o candidato JK km 41,3

Luis decidiu, validando os pontos no Google Earth: "JK candidato
km 41,3 (novo) — 60 — provável ambos (cadastrar) - Não inserir".

- **Ponto vetado:** JK candidato km 41,3 da ida
  (-19.926888, -43.987858), limite 60, provável ambos, levantado na
  reauditória da ida de 30/12 (95→45→65 sem bip).
- **Não inserir** na base nem na futura v1.6, e **não voltar a
  propor** este candidato em auditorias seguintes, mesmo que a
  assinatura de redução reapareça nas passagens.
- Removido da lista pronta para a v1.6 (era o item 6; a lista foi
  renumerada) e do KMZ/KML de validação (estava como alfinete azul
  "JK candidato km 41,3 (novo) — 60 — provável ambos (cadastrar)").
  Pasta azul passou de 3 para 2 pontos (Ipiranga e Alterosa-ida).
  Contagem após a remoção: 36 alfinetes de radar + 2 traçados =
  38 placemarks.
- **Nenhuma nova versão do app** — Luis ainda tem mais pontos a
  inserir e só gera versão quando pedir; por ora só base e
  KMZ/KML de validação.

## Ponto inserido por Luis em 2026-12-30 (11h10) — JK novo sentido Betim

Luis mandou: "INserir radar, sentido Betim: 19°55'54.67"S;
44°0'49.74"O" (limite não declarado; **60 presumido pelo trecho**,
a confirmar).

- **Coordenada decimal: -19.9318528, -44.0138167** (DMS original
  acima).
- **Onde cai:** Av. Presidente Juscelino Kubitschek (Contagem),
  sobre a rota gravada — volta de 28/12 a **10 m** do ponto
  (km 10,64 da volta), volta de 23/12 a 12 m, ida de 30/12 a 22 m
  na pista contrária.
- **Novo, sem remodelação:** o ponto mais próximo da base é o
  JK novo 2 (só BH), a **637 m** — provável par deslocado da pista
  contrária: é o equipamento da volta cuja redução aparecia sem
  dono na altura do JK novo 2 (ressalva de 10h41). Entra como ponto
  novo na pasta roxa do KMZ/KML.
- **Sentido: só Betim** (lançamento dele; não é ambos). Comportamento
  confirma: voltas com assinatura limpa — 28/12 **96→58→83 km/h**,
  23/12 **94→56→81**, patamar de 60; idas sem redução no ponto —
  90/95/97 km/h (23/28/30), atravessando acelerando.
- KMZ/KML de validação regenerados (37 alfinetes de radar +
  2 traçados = 39 placemarks; pasta roxa passa a 4 pontos novos).
  **Nenhuma nova versão do app** — Luis ainda tem mais pontos a
  inserir e só gera versão quando pedir. Para a futura v1.6:
  incluir JK novo sentido Betim, 60 presumido, só Betim, com a
  coordenada de Luis.

## Ponto inserido por Luis em 2026-12-30 (11h12) — par Betim do JK novo 3

Luis mandou: "INserir radar, sentido Betim: 19°56'12.49"S;
44°1'52.80"O" (limite não declarado; **60 presumido pelo trecho**,
a confirmar).

- **Coordenada decimal: -19.9368028, -44.0313333** (DMS original
  acima).
- **Onde cai:** Av. Presidente Juscelino Kubitschek (trecho
  Teresa Cristina/JK, divisa Contagem/BH), sobre a rota gravada —
  voltas de 23 e 28/12 a **13 m** do ponto.
- **Par da pista contrária, desmembrado:** fica a **~12 m** do
  JK novo 3 (coordenada de Luis sentido BH, lançada às 10h38).
  Em vez de remodelar e sobrescrever a coordenada BH dele, o
  lançamento sentido Betim entra como **ponto próprio, só Betim**,
  na pasta roxa; e o **JK novo 3 foi corrigido de "ambos" para
  só BH** — são dois equipamentos, um por pista, no mesmo ponto
  longitudinal (mesmo padrão do JK novo 2 e seu par Betim).
- **Comportamento confirma:** voltas com assinatura — 28/12
  **100→57→89 km/h**, 23/12 **72→62→90** (mín. 54 logo após),
  patamar de 60; idas também reduzem ali (89→57 na de 30/12),
  mas pelo par sentido BH.
- KMZ/KML de validação regenerados (38 alfinetes de radar +
  2 traçados = 40 placemarks; pasta roxa passa a 5 pontos novos;
  JK novo 3 renomeado "só BH"). **Nenhuma nova versão do app** —
  Luis ainda tem mais pontos a inserir e só gera versão quando
  pedir. Para a futura v1.6: JK novo 3 só BH com a coordenada
  dele + par sentido Betim, 60 presumido, só Betim, com a
  coordenada dele.

## Base aberta Pardal (MG) — cruzamento em 2026-12-30, sem cadastro

Luis decidiu não criar conta no MapaRadar e usar base aberta
alternativa. Baixado o Pardal (github.com/murkiriel/pardal), release
`dados-2026-12-29`, arquivo `pardal-MG.zip` (gerado em 2026-12-29
15:57 UTC). Licença ODbL 1.0; base derivada do OpenStreetMap,
© colaboradores do OpenStreetMap; fontes dos radares do pacote:
ANTT, BHTRANS, DER-MG, DNIT, INMETRO, JUIZ-DE-FORA, OSM, PRF.
Não é fonte oficial; a sinalização da via prevalece. Cópia local:
`~/workspace/motocomputador-app/pardal/radares-MG-2026-12-29.csv`
+ `LICENCA-DADOS.txt`.

MG: 2.475 radares (2.251 FIXED, 224 RED_LIGHT; 2.391 ativos).
Campos: `lat,lng,kind,limit_kmh,source,active,end_lat,end_lng,
direction_deg` — sem nome de via/endereço; rumo só em 173 pontos;
limite vazio em 352.

Cruzamento com a rota gravada (ida 30/12, volta 28/12, ida/volta
23/12): 61 pontos Pardal a ≤100 m da rota; 38 com correspondente
nosso a ≤100 m (muitas duplicatas por pista/fonte: BHTRANS+OSM,
pares) e 23 sem correspondente (14 FIXED, 9 RED_LIGHT), em
aglomerados: 3× 80 na BR-381 em -19.9643,-44.1714 (um ANTT, rumo
254°, volta a 72–88 km/h, ~0,8 km do nosso Bandeirantes); 80 na
saída VE/BR-381 -19.9611,-44.1547 e par -19.9599,-44.1546;
sinal na Teresa Cristina -19.9188,-43.9683 (6 pontos) e
-19.9199,-43.9566 (3 pontos); JK 60/70/80 em
-19.9346,-44.0046 / -19.9337,-44.0073 / -19.9328,-44.0085 com
passagem a 81–114 km/h sem redução (este último já refutado pelo
comportamento); 60 BHTRANS -19.9235,-43.9783 (volta a 52 km/h);
40 OSM perto do Alterosa e do Bandeirantes.

Nossos sem Pardal próximo (≤150 m): VE futuro terminal (809 m),
BR-381 km 493,3 (1.612 m — o Pardal próximo é o ponto 110 do
Luis, km ~494,9, a 44 m de um OSM sem limite), VE 4435 (288 m),
Teresa Cristina × Manhumirim (271 m), aglomerado JK desativado
(208 m), BR-381 km 483,9 anulado (1.104 m), VE novo entre 3550 e
9100 do Luis (386 m). Bandeirantes nosso tem OSM 40 a 113 m.

KMZ de comparação para validação no Google Earth:
`~/workspace/your_files/radares-pardal-comparacao-2026-12-30.kmz`
(+ .kml): pasta amarela Pardal sem correspondente, pasta ciano
Pardal com correspondente, pasta laranja nossa base (38).
**Nenhum ponto Pardal cadastrado, base e app sem alteração** —
só entra o que Luis validar, pelo critério dele (onde não
diminui, não é radar no sentido dele).

## Base Pardal incluída em 2026-12-30 — camada própria, sem excluir nada nosso

Luis decidiu, após o cruzamento: "Incluir a nova base. Não excluir
nada em função dela. Quando coincidir, prevalece nossa base até o
momento." Aplicado assim, **sem nova versão do app** (v1.6 só
quando ele pedir):

- Dos **61 pontos Pardal a ≤100 m da rota**, **38 coincidiram**
  com ponto nosso (correspondente a ≤100 m) e foram **suprimidos,
  sem duplicar** — prevalece nossa base, inclusive coordenadas
  remodeladas de Luis, sentidos e limites nossos, mesmo quando o
  Pardal diverge (ex.: OSM 80 a 29 m do JK novo 1, que segue
  60 ambos; OSM sem limite a 44 m do BR-381 ~km 494,9 de Luis,
  que segue 110 sentido BH).
- **23 pontos entraram** como camada própria "Pardal" (amarela no
  KMZ/KML principal), **não validados pelo comportamento**, com
  tipo/limite/fonte/ativo/rumo da fonte: 14 FIXED e 9 RED_LIGHT;
  limites 80×7, 60×4, 40×2, 70×1 e 9 sem limite (os de sinal);
  rumo informado em só 1 dos 23 (ANTT 80, 254°). Sentido dos
  demais é desconhecido — não presumir "ambos".
- **Nada nosso foi excluído, movido ou alterado** em função do
  Pardal: os 38 alfinetes anteriores (incl. desativados/anulado e
  os 5 inseridos por Luis) e os 2 traçados foram preservados
  elemento a elemento no KML regenerado.
- Aglomerados/duplicatas internos do Pardal foram mantidos como
  vieram (não excluir nada): ex. 6 RED_LIGHT BHTRANS em
  -19.9188,-43.9683, 3 em -19.9199,-43.9566 e 3× 80 na BR-381 em
  -19.9643,-44.1714. Para a futura v1.6, antes de bipar a camada
  Pardal é preciso validar pelo comportamento/sinalização e
  tratar aglomerado (supressão de bip duplicado, como 12311/4435)
  e sentido — senão vira alarme falso/duplicado, contra o critério
  de Luis (onde não diminui, não é radar no sentido dele).
- Fonte: Pardal MG `dados-2026-12-29`, ODbL 1.0,
  © colaboradores do OpenStreetMap; cópia local em
  `~/workspace/motocomputador-app/pardal/radares-MG-2026-12-29.csv`.
  KMZ/KML principal regenerado com a camada:
  `~/workspace/your_files/radares-ida-volta-2026-12-30.kmz` (+ .kml)
  — **61 alfinetes de radar (38 nossos + 23 Pardal) + 2 traçados =
  63 placemarks**. O KMZ de comparação segue como registro do
  cruzamento (61 Pardal: 23 sem + 38 com correspondente).

### Os 23 pontos Pardal incluídos (não validados pelo comportamento)

| # | Lat, lon | Tipo | Limite | Fonte | Rumo | Nosso mais próximo | Rota (ida 30/12 / volta 28/12) |
|---|---|---|---|---|---|---|---|

| 1 | -19.934638, -44.004607 | FIXED | 60 | BHTRANS+OSM | — | 1012 m — JK novo sentido Betim (inserido por Luis) — 60 — sentido Betim | ida 30/12 13 m (passagem 96 km/h), volta 28/12 31 m (passagem 114 km/h) |
| 2 | -19.919898, -43.956578 | RED_LIGHT | — | BHTRANS | — | 957 m — Teresa Cristina 888 — 60 — ambos | ida 30/12 69 m (passagem 36 km/h), volta 28/12 133 m (passagem 52 km/h) |
| 3 | -19.920023, -43.956632 | RED_LIGHT | — | BHTRANS | — | 956 m — Teresa Cristina 888 — 60 — ambos | ida 30/12 81 m (passagem 38 km/h), volta 28/12 141 m (passagem 52 km/h) |
| 4 | -19.91975, -43.956814 | RED_LIGHT | — | BHTRANS | — | 929 m — Teresa Cristina 888 — 60 — ambos | ida 30/12 84 m (passagem 35 km/h), volta 28/12 105 m (passagem 52 km/h) |
| 5 | -19.964181, -44.171165 | FIXED | 80 | OSM | — | 852 m — BR-381 Bandeirantes — 80 — só casa | ida 30/12 1258 m (passagem 116 km/h), volta 28/12 8 m (passagem 88 km/h) |
| 6 | -19.96438, -44.171413 | FIXED | 80 | OSM | — | 821 m — BR-381 Bandeirantes — 80 — só casa | ida 30/12 1277 m (passagem 117 km/h), volta 28/12 11 m (passagem 81 km/h) |
| 7 | -19.964349, -44.171924 | FIXED | 80 | ANTT | 254° | 771 m — BR-381 Bandeirantes — 80 — só casa | ida 30/12 1330 m (passagem 117 km/h), volta 28/12 12 m (passagem 72 km/h) |
| 8 | -19.933709, -44.007335 | FIXED | 70 | BHTRANS | — | 709 m — JK novo sentido Betim (inserido por Luis) — 60 — sentido Betim | ida 30/12 100 m (passagem 81 km/h), volta 28/12 106 m (passagem 93 km/h) |
| 9 | -19.926803, -43.952512 | FIXED | 60 | OSM | — | 581 m — Amazonas x Contorno — sinal — sinal — Centro/Bairro | ida 30/12 93 m (passagem 23 km/h), volta 28/12 304 m (passagem 3 km/h) |
| 10 | -19.932838, -44.008509 | FIXED | 80 | OSM | — | 566 m — JK novo sentido Betim (inserido por Luis) — 60 — sentido Betim | ida 30/12 9 m (passagem 90 km/h), volta 28/12 9 m (passagem 91 km/h) |
| 11 | -19.961129, -44.154712 | FIXED | 80 | OSM | — | 465 m — BR-381 Contorno Betim — 80 — só casa | ida 30/12 6 m (passagem 72 km/h), volta 28/12 132 m (passagem 88 km/h) |
| 12 | -19.923478, -43.978253 | FIXED | 60 | BHTRANS | — | 449 m — JK 4333 — 60 — só BH | ida 30/12 50 m (passagem 69 km/h), volta 28/12 5 m (passagem 52 km/h) |
| 13 | -19.918918, -43.968332 | RED_LIGHT | — | BHTRANS | — | 370 m — Teresa Cristina 888 — 60 — ambos | ida 30/12 4 m (passagem 14 km/h), volta 28/12 19 m (passagem 48 km/h) |
| 14 | -19.918871, -43.968355 | RED_LIGHT | — | BHTRANS | — | 370 m — Teresa Cristina 888 — 60 — ambos | ida 30/12 1 m (passagem 14 km/h), volta 28/12 13 m (passagem 48 km/h) |
| 15 | -19.918756, -43.968354 | RED_LIGHT | — | BHTRANS | — | 364 m — Teresa Cristina 888 — 60 — ambos | ida 30/12 10 m (passagem 10 km/h), volta 28/12 5 m (passagem 48 km/h) |
| 16 | -19.918717, -43.968374 | RED_LIGHT | — | BHTRANS | — | 364 m — Teresa Cristina 888 — 60 — ambos | ida 30/12 15 m (passagem 10 km/h), volta 28/12 6 m (passagem 48 km/h) |
| 17 | -19.959974, -44.154589 | FIXED | 80 | OSM | — | 361 m — BR-381 Contorno Betim — 80 — só casa | ida 30/12 99 m (passagem 82 km/h), volta 28/12 20 m (passagem 84 km/h) |
| 18 | -19.959819, -44.154643 | FIXED | 80 | OSM | — | 354 m — BR-381 Contorno Betim — 80 — só casa | ida 30/12 116 m (passagem 82 km/h), volta 28/12 3 m (passagem 84 km/h) |
| 19 | -19.930604, -44.09844 | FIXED | 60 | OSM | — | 350 m — VE Tropical km 21,3 — 60 — só Betim/casa | ida 30/12 85 m (passagem 119 km/h), volta 28/12 93 m (passagem 94 km/h) |
| 20 | -19.918544, -43.968118 | RED_LIGHT | — | BHTRANS | — | 331 m — Teresa Cristina 888 — 60 — ambos | ida 30/12 13 m (passagem 35 km/h), volta 28/12 5 m (passagem 52 km/h) |
| 21 | -19.918577, -43.968096 | RED_LIGHT | — | BHTRANS | — | 331 m — Teresa Cristina 888 — 60 — ambos | ida 30/12 9 m (passagem 35 km/h), volta 28/12 0 m (passagem 52 km/h) |
| 22 | -19.95257, -44.152861 | FIXED | 40 | OSM | — | 208 m — Alterosa — 60 — só casa | ida 30/12 71 m (passagem 70 km/h), volta 28/12 15 m (passagem 50 km/h) |
| 23 | -19.966255, -44.179912 | FIXED | 40 | OSM | — | 113 m — BR-381 Bandeirantes — 80 — só casa | ida 30/12 2114 m (passagem 118 km/h), volta 28/12 96 m (passagem 85 km/h) |

Para a futura v1.6 (só quando Luis pedir): camada Pardal acima
entra como candidata não validada; coincidência com ponto nosso
continua prevalecendo nossa base; nada nosso sai em função dela.

