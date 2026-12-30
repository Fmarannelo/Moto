# Motocomputador v1.6 (`br.caju.motocomputador`)

Aplicativo Android nativo (Java 8, `minSdk 26`, `targetSdk 35`) sem Gradle, compilado via `aapt2 + javac + d8 + zipalign + apksigner` (`build.sh`), com painel inspirado no **Mustang 1966**, alertas de radar em **3 camadas** (`radares.json`), áudio Bluetooth (contrabaixo E1 + sirene/voz "Danger!"), integração opcional com Galaxy Watch (Wearable Data Layer) e telemetria estendida da **Triumph Bonneville T100**.

## O que mudou na v1.6

### 1. Correções de bugs da v1.5
* **`CsvProvider.java`:** corrigida a pasta privada de `"pedais"` para `"trajetos"` (com fallback legado para `"pedais"` e suporte a `.json`).
* **Versão no rodapé:** lida dinamicamente do `PackageManager` (`v1.6`), eliminando a divergência `v1.3`/`v1.4` no código vs. `1.5` no manifesto.
* **`FitEncoder.java`:** elevado o corte de potência em `preparar()` de `2.000 W` para `50.000 W` (compatível com o teto de 50 kW da moto).
* **Ciclo de vida e `MediaStore`:** limpeza completa em `onDestroy()` (`receptorBateria`, `sensorManager`, `locationManager`, `AudioAlerta`, `RelogioAlerta`, `ioThread`) e remoção de cópia anterior antes de regravar arquivos em `Documentos/Motocomputador` (sem duplicatas).

### 2. Interface Mustang 1966 refatorada (`weightSum = 100.0` exato)
* **Tela de Pilotagem limpa:** mostrador central ampliado (**51,6%** da altura vs. 41,6% na v1.5), com `TEMPO MOVIMENTO` / `TEMPO TOTAL` nos cantos superiores e `ALTIMETRIA` / `TEMP. AMBIENTE` nos cantos inferiores (toque longo nos tempos ou sobre `DISTÂNCIA` zera sem poluir a tela com botões `ZERAR`).
* **Ponteiro desobstruído:** o ponteiro vermelho passa *por trás* dos medalhões centrais (velocidade digital dourada, distância, potência e placa de radar), mantendo a ponta visível na escala.
* **Barra de LEDs vintage:** `VIB 58-62`, `SOM RADAR`, `CAPACETE BT`/`ALTO-FAL.` e `RELÓGIO` compactados em indicadores luminosos clicáveis (toque longo em `SOM RADAR` testa os sons; toque longo em `RELÓGIO` testa o pulso).
* **Alerta Contextual no próprio mostrador:** ao entrar no raio de alerta de um radar no sentido válido, o arco interno exibe zona segura verde (até `limite - 5`) e vermelha acima dela, placa circular regulamentar (`60` / `80` / `110`), distância em destaque, barra regressiva, `LIMITE ALVO` e `TTC RESTANTE`.
* **Painel `⚙ AJUSTES` separado:** chaves toggle cromadas (vibração, som, TTC dinâmico, relógio, modo bolso, contraste solar automático, alerta camada Pardal), gestão do `radares.json` (importar CSV Pardal, revisar pontos marcados em campo, fontes/ODbL), calibração, varredura, exportação CSV/FIT, teste de som/BT, sair e perfil físico da T100 (rendimento térmico ajustável de 20% a 28%).
* **Atalho com luva:** duplo toque em **Volume −** (em até 500 ms) aciona `MARCAR PONTO` sem olhar para a tela.

### 3. Desempenho, Áudio e Filtros de Radar
* **Cache em `Bitmap`:** `FundoMetalView`, `VelocimetroView` e `OdometroView` pré-renderizam camadas estáticas em `onSizeChanged()` e só invalidam quando há variação real; `IconeView` reutiliza `Path`/`RectF`/`Shader`.
* **I/O em `HandlerThread` dedicada:** gravação de CSV (10 Hz) e eventos fora da thread de UI, com `CountDownLatch` no fechamento (`fecharApp()`).
* **Top 3 e recursos otimizados:** Top 3 recalculado só quando entra novo candidato (com teto de lista em memória); `Debug.getMemoryInfo()` a cada 5 s (e pausado com a tela apagada).
* **`AudioAlerta.java`:** buffers PCM (puxada E1 Karplus-Strong 1x/2x + ciclo sirene/`danger1.wav`+`danger2.wav`) pré-gerados uma única vez em background; detecção BT via `AudioDeviceCallback`; `setCommunicationDevice()` em API 31+ com fallback SCO legado; `trackSirene` protegido por `synchronized`.
* **Motor de radar (`Radar.java` + `RadarRepository.java`):**
  * **3 camadas em `radares.json`** (grade espacial de 0,01°): **36 `validados`** (12 remodelações + 6 novos + correções de sentido de 30/12/2026), **5 `vetados`** (blacklist persistente: JK km 41,3, JK 6585/7201 e dois OSM 80 refutados) e **2.338 `base_aberta`** ativos do Pardal MG (`dados-2026-12-29`, 51 suprimidos por `validados`, 2 por `vetados`, 84 inativos filtrados).
  * **Antecedência por tempo (TTC 12 s):** `max(300 m, vel_ms × 12)` com teto de `500 m` (~367 m a 110 km/h na Fernão Dias).
  * **Filtro `bearingAccuracy`** (`API 26+`): descarta rumos com imprecisão >35° sob viadutos.
  * **Confirmação lateral de 2 fixes** (ou 1 fix se ≤15 m) e projeção pelo eixo de `r.rumo` quando conhecido.
  * **Supressão explícita de par próximo:** `VE 4435` suprime bip se `VE 12311` disparou nos últimos `30 s` (~286 m).
  * **Camada Pardal desligada por padrão** para alertas sonoros (`alertarCamadaPardal = false`), evitando falsos alarmes até validação em campo.

### 4. Novas métricas (`resumo_trajeto_*.csv`)
Mantém as 53 colunas do CSV bruto (`trajeto_*.csv`) e amplia o resumo com:
* Suavidade geral (fórmula v1.3 calibrada em 23/12/2026 = 8,0), **Fluxo Livre (>20 km/h)**, **Trânsito (≤20 km/h)** e **% coasting/freio-motor**.
* Energia mecânica (kWh), litros estimados e **consumo estimado (`km/L`)** (rendimento térmico configurável em Ajustes).
* **Velocidade de cruzeiro mediana**, qualidade GPS (`% ≤10 m`), **lean angle máximo** esq/dir (somente Modo Guidão), melhores parciais **0–60**, **0–100**, **60–100** e **80–100 km/h**.
* Distribuição de tempo por faixa (`<10`, `10–60`, `60–80`, `80–110`, `≥110 km/h`), **score de conformidade em radares** e tabela de passagens marcando `[SUSPEITO_FALSO]`.

## Como gerar o APK (`.apk`)

### Opção A — Local (Linux/macOS/WSL com JDK 17 + Android SDK)
1. Se for usar o app do relógio (`alerta-relogio-app`), copie sua `debug.keystore` existente para a raiz desta pasta **antes** de compilar (o Wearable Data Layer exige mesmo pacote **e** mesma assinatura).
2. Configure `JAVA_HOME` e `ANDROID_HOME` (com `build-tools/34.0.0` e `platforms/android-35`) e execute:
   ```bash
   chmod +x build.sh
   ./build.sh
   ```
3. Saída: `motocomputador-v1.6.apk` alinhado e assinado.

### Opção B — Na nuvem via GitHub Actions (sem Android Studio)
1. Crie um repositório privado no GitHub e envie o conteúdo desta pasta (incluindo a pasta oculta `.github/workflows/build-apk.yml` e os `.aar` em `libs/`).
2. Acesse a aba **Actions → Build APK Motocomputador v1.6 → Run workflow**.
3. Ao finalizar, baixe o artefato `motocomputador-v1.6-apk`.

## Atualizar a base Pardal MG fora do app
```bash
python3 processar_pardal.py radares-MG-AAAA-MM-DD.csv res/raw/radares.json
```
Ou importe o CSV diretamente no celular em **`⚙ AJUSTES → IMPORTAR CSV PARDAL`** (suas camadas `validados` e `vetados` são sempre preservadas).

## Créditos e Licença de Dados
Camada `base_aberta`: **Pardal MG (`dados-2026-12-29`)**, licença **ODbL 1.0**, © colaboradores do OpenStreetMap (`https://www.openstreetmap.org/copyright`). Fontes originais: ANTT, BHTRANS, DER-MG, DNIT, INMETRO, JUIZ-DE-FORA, OSM, PRF. A sinalização da via sempre prevalece. Consulte `LICENCA-DADOS.txt`.

## Nota de arquitetura / próximos passos (v1.7)
Na v1.6, a orquestração de GPS/sensores/alertas permanece na `MainActivity` pareada ao `RideService` em primeiro plano (mesmo ciclo de vida da v1.5, agora com limpeza completa em `onDestroy()` e pausa de UI quando `!telaAtiva`). A migração completa do motor para dentro de um `RideService` vinculado via `Binder` fica planejada para a v1.7.

## Nota de validação
Este pacote passou por verificação estática em Python (balanceamento de chaves/parênteses/colchetes, package/imports/símbolos entre os 16 arquivos Java, `API 26–35` guards, `weightSum = 100.0`, folga geométrica do mostrador para 1080×2340 e 1080×2400, XML, JSON e `bash -n build.sh`), mas **não foi compilado com `javac`/`android.jar` nem testado em aparelho real** neste ambiente.
