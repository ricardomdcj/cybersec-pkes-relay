# Marco 5: tarefas que faltam

Ordem: da mais fácil para a mais difícil. Entrega do artigo e materiais: **07/12/2026** (SIGAA). Vídeo e slides: **09/12/2026**. Resultado: 11/12.

Origem das tarefas: `PLANO.md`, `IA-declaracao.md`, `REFERENCIAS-verificacao.md` e o parecer do professor sobre os Marcos 1 a 4 (30/11, aprovado para o Marco 5 com revisão moderada).

Legenda: **[agora]** dá para resolver só com o que já temos. **[precisa de material]** depende de dado, decisão, ferramenta ou ação de outra pessoa.

---

## Nível 1: rápido, mecânico [agora]

- [x] **T01. Guardar o parecer no repo.** Copiar o PDF do parecer para `marco5/` e registrar o que ele pede. O PDF fica só na máquina (está no `.gitignore`), porque traz as notas e o repositório é público.
- [x] **T02. Remover o DOI vazio/fictício e os metadados do template IEEE Access.** DOI, volume, ano, datas placeholder (received/accepted/published) e cabeçalhos editoriais não atribuídos, em `paper-pt.tex`, `paper-en.tex` e no artigo-base.
- [x] **T03. Padronizar a data de entrega nos materiais.** 07/12 no PPTX (slide final), no `PLANO.md` e nos textos.
- [x] **T04. Slide 11 do PPTX:** trocar "8–10 campanhas" por "10 a 28 campanhas" (10+10 por distância, 28+28 em 2,24 m).
- [x] **T05. Slide 4 do PPTX:** remover o placeholder "R$ poucos reais" da nota do apresentador.
- [x] **T06. Páginas das referências b22 (817–822) e b23 (282–289).**
- [x] **T07. Atualizar a memória do projeto** (datas 07/12 e 09/12, fonte do Marco 4 já commitada, referências verificadas, parecer recebido).

## Nível 2: texto do artigo [agora]

- [x] **T08. Uniformizar o número de campanhas.** O parecer cita 117, o repo e o seminário 137. Conferir `data/runs/INDEX.csv`, ver o que o artigo diz e deixar o mesmo número em todo lugar (PT, EN, slides, README).
- [x] **T09. Tirar linguagem de disciplina:** "gate", "aula", "Marco", "etapa", promessa futura. O artigo final precisa ser autônomo.
- [x] **T10. Passar o texto para o passado** e retirar viabilidade e cronograma.
- [x] **T11. Padronizar siglas e termos.** Definir cada sigla na primeira ocorrência; conferir nomes próprios, autoria, filiação e idioma.
- [x] **T12. Separar fato, resultado, inferência e recomendação.** Revisar "demonstrar", "comprovar", "validar" para que cada verbo corresponda ao desenho do estudo.
- [x] **T13. Rebaixar generalizações a Tesla, CCC e Phone as a Key** que não foram testadas diretamente. Restringir tudo à bancada de quatro CYD.
- [x] **T14. Pôr cada limitação junto da afirmação afetada** e manter uma seção consolidada de ameaças à validade.
- [x] **T15. Explicitar a diferença entre relay analógico/PHY, link-layer criptografado e proxy GATT.** É a limitação determinante apontada no parecer: o protótipo termina duas conexões GATT e usa ESP-NOW.
- [x] **T16. Justificar formalmente a amostra abaixo de 30 campanhas por condição** (10 em 0,52 e 0,99 m). Explicar por que a inferência por campanha com bootstrap em cluster ainda se sustenta e o que a amostra menor não permite afirmar.
- [ ] **T17. Condensar a análise causal** e manter PT e EN em sincronia.
- [x] **T18. Inserir o bloco de declaração de uso de IA** (rascunho em `IA-declaracao.md`, PT e EN). Sem apêndice de prompts, a não ser que o professor peça.
- [x] **T19. Recompilar PT e EN** (9 e 8 páginas esperadas, 0 erros, 0 referências indefinidas) e regenerar os PDFs.

## Nível 3: dados e repositório [agora, com cuidado]

- [x] **T20. Hashes SHA-256.** Regenerar ou corrigir (problema de CRLF) e conferir contra os arquivos.
- [x] **T21. `data/runs/README.md`:** adicionar a seção da campanha M-19 a 0,52 m se faltar. Atualizar o README principal.
- [x] **T22. Dicionário dos dados.** Descrever colunas e unidades dos CSV, `INDEX.csv` e `RUN_META`.
- [x] **T23. Lista de materiais (BOM)** da bancada: quatro CYD, cabos, fonte, posição dos módulos, versões de firmware e ESP-IDF.
- [x] **T24. Instruções de reprodução** do pacote (como regenerar tabelas e figuras a partir dos dados).
- [x] **T25. Decomposição do RTT com incerteza.** Verificar nos logs existentes (`CSV`, `CSVA`, `CSVB`) quanto dá para separar: GATT, ESP-NOW, processamento local, reconexão BLE. O que os dados não separarem deve ser declarado como limitação, não estimado. **Só a verificação é imediata; a análise pode exigir dados que não temos.**

## Nível 4: precisa de ação dos autores ou de material novo

- [ ] **T26. Johny revisa o artigo consolidado** (PT e EN) antes da entrega.
- [ ] **T27. Reler os trabalhos citados** para as afirmações atribuídas a b2, b5–b8, b10 e b22–b26 (a verificação cobriu metadados, não o texto integral).
- [ ] **T28. Atualizar o Overleaf do professor** com a versão final até 07/12 (não precisa de ZIP).
- [ ] **T29. Release imutável.** Criar a tag no GitHub, `CITATION.cff` e licença conferida. O **DOI** sai do Zenodo, ligado ao repo; precisa da conta e da autorização de vocês.
- [ ] **T30. Entregar no SIGAA (07/12):** PDF do artigo e materiais complementares.
- [ ] **T31. Slides finais (PPTX):** versão para 09/12, com data, número de campanhas, linha de IA e link do repo. Subir o PPTX e colocar o link no SIGAA.
- [x] **T32. Roteiro do vídeo de 20 a 25 min.** Estender o roteiro do seminário (~14 min): história do caso, ataque e abordagem, documentos de apoio, hipóteses e casos não testados, análise do grupo.
- [ ] **T33. Gravar o vídeo** e publicar no YouTube como não listado; link no SIGAA em 09/12.

## Nível 5: só com novos experimentos (opcional, provavelmente fora do prazo)

- [ ] **T34. Completar 30 campanhas por condição** em 0,52 e 0,99 m. Exige a bancada montada e tempo. A alternativa é a T16.
- [ ] **T35. Testar criptografia de enlace BLE.** Exige mudança de firmware.
- [ ] **T36. Relay de link-layer/PHY ou plataforma comercial controlada.** Fora do alcance da bancada atual. Entra em "trabalhos futuros", não como tarefa de entrega.
- [ ] **T37. Isolar a causa da cauda rápida do RTT relayed** (mínimo de 107,4 ms em 8 de 50 rodadas de uma campanha de replicação). Se não houver tempo, declarar como pergunta em aberto, como já está nas respostas do roteiro.

---

## Ordem sugerida até 07/12

1. T01 a T07 (resolvido em uma hora).
2. T08, T16 e T25-verificação, porque mudam o que o texto pode afirmar.
3. T09 a T19 (texto), depois T20 a T24 (repo).
4. T26 a T30 (revisão, release e entrega).
5. T31 a T33 para 09/12.
6. Nível 5 só se sobrar tempo, e provavelmente como trabalho futuro.

---

## Estado em 05/12/2026

**O artigo final é `marco5/artigo-final/artigo-final-pt.tex`** (23 páginas, 0 erros, 0 referências indefinidas). É uma cópia do artigo-base do Marco 4, com as figuras em `marco5/artigo-final/figures/`, geradas em português por `python -I tools/make_paper_figures.py --lang pt --out marco5/artigo-final/figures`. A entrega é só em português: o professor não pediu inglês. `paper/pt` e `paper/en` são as versões curtas antigas e ficam como material complementar.

O que mudou no artigo final:
- **T08/T09/T10:** 137 campanhas; sem "Marco", "Gate", "Etapa", "disciplina", nota de rodapé de disciplina e linha de DOI vazia; seção "Viabilidade e Cronograma" removida; equação duplicada e parágrafo antigo do plano estatístico (10 000 reamostragens, regressão logística) removidos; "ordem randomizada" corrigida para alternada.
- **T11:** siglas definidas na primeira ocorrência (RTT, RSSI, GATT, HMAC, CYD, RKE, MCPR, UWB, HRP, PHY, MAC, AUC/ROC, IC, CAN, IoT, API, SIG, CCC, ADAC, NFC, TDoA, MitM, USRP; legenda da tabela de registros para CVE, NVD, CWE, CVSS, KEV, EPSS). Rótulos "RESUMO" e "PALAVRAS-CHAVE" em português. Figuras em português.
- **T12:** "valida experimentalmente" virou "mede"; "o que sustenta H2" (difusão) virou "compatível com H2, mas não a testa"; H2 sustentada só até 2,24 m.
- **T13:** a folga temporal "típica de chaves BLE" agora é hipótese que a bancada não testa; a contribuição 3 não promete mais a distância de falha.
- **T14/T15/T16:** limitações junto das afirmações (diferença mínima detectável de ~68 ms no resultado de distância; três classes de relay; justificativa da amostra).
- **T25 (decomposição do RTT):** nova Seção "Decomposição do tempo de ida e volta" e Tabela 13. Script novo `tools/legs_by_campaign.py` (lê o `rounds.csv` de `tools/analyze_conditions.py`). Resultado a 2,24 m: verificador–B 156 ms, túnel ESP-NOW 24,5 ms, A–chave 207 ms; o processamento local não foi isolado e a reconexão BLE não entra no RTT (declarado).
- **T18:** bloco "Uso de Inteligência Artificial Generativa" logo após o resumo e uma frase em "Ferramentas e versões".
- Fig. 6 agora inclui o grupo de 0,52 m com M-19, que faltava (também corrigido em `paper/figures`).

**T17 (condensar a análise causal):** não foi feito de propósito. O parecer não pede, e cortar tabelas avaliadas no M3 arrisca perder nota. Fica como opção se sobrar tempo.

**Título trocado** para "Uma Medição Experimental Motivada pelo PKES Relay Attack" (decisão do Ricardo, 05/12).

**Acréscimos de 05/12 (conferidos contra o cronograma do SIGAA, impresso em 22/09; o parecer de 30/11 tem prioridade):**
- [x] **T38.** Linha do tempo do caso (Tabela "Linha do tempo do caso", na seção de evidências), só com fatos das referências.
- [x] **T39.** Seção "Respostas às Perguntas de Pesquisa", com RQ1 a RQ3, o que se generaliza e o que é específico, e pontos fortes e fracos.
- [x] **T40.** Tabela de controles na Discussão: causa tratada, causa ou sintoma, tipo, evidência, custo e risco residual.

O artigo final está com 23 páginas (depois da revisão externa e do ajuste de posicionamento das tabelas e figuras, 07/12). Nenhum documento da disciplina define limite de páginas.

**Repositório (05/12):**
- [x] **T20.** 286 dos 567 hashes tinham sido calculados sobre cópias CRLF do Windows e falhariam no Linux, no macOS e no ZIP do GitHub. Agora `.gitattributes` (`data/** -text`) mantém os bytes iguais em qualquer sistema, `tools/make_sha256sums.py` gera o arquivo (e `--check` confere), e os 568 arquivos conferem com `sha256sum -c data/SHA256SUMS.txt` a partir da raiz.
- [x] **T21.** Seção "M-19 campaigns at 0.52 m" em `data/runs/README.md`, montada a partir dos logs (sessões, offsets, firmware `d795f50+mod` e relays `8d27b6a` com `DELAY set=0 ms`).
- [x] **T22.** `data/DICTIONARY.md`: cada arquivo e cada coluna (INDEX.csv, manifest.json, linhas CSV/CSVA/CSVB/RUN_META, rounds.csv, análises, SHA256SUMS).
- [x] **T23/T24.** `README.md` na raiz (não existia): escopo, lista de materiais, firmware de cada série, passos de reprodução testados, principais resultados e nota de IA. `TESTING.md` não manda mais para o ramo antigo `cyd-port`.
- **Defeito corrigido em `tools/analyze_cutoff.py`:** as seções 5, 6 e 8 selecionavam campanhas por `"M-19" in nome`, o que passou a incluir as séries de 0,99 e 0,52 m gravadas depois. Agora ficam restritas a 2,24 m. As seções 5 a 9, de onde saem os números do artigo, voltaram a ser idênticas ao arquivo publicado; as seções 1 a 4 (que juntam todas as campanhas, por definição) agora incluem as séries novas.
- **Reprodutibilidade conferida:** rerodar `analyze_conditions`, `paper_stats`, `analyze_delay`, `analyze_cutoff` e `run_index` gera os arquivos publicados byte a byte (os geradores agora gravam LF).

**05/12, continuação:**
- [x] **T32.** `marco5/Roteiro_Video.md` e `.pdf`: 20 slides, cerca de 23 min (Johny ≈ 12, Ricardo ≈ 11), com falas completas para os dois e o mapa de cada slide para os itens do e-mail do professor (histórico, ataque, documentos/CVEs, hipóteses, casos não testados, análise). Seis slides novos: 2, 4, 5, 10, 15 e 16.
- [~] **T29.** `CITATION.cff` criado (versão `1.0-marco5`). Falta a tag/release no GitHub, que depende de commit e push. O DOI do Zenodo **não foi pedido como requisito** (só aparece como sugestão no parecer) e fica opcional.
- [x] **T31.** `marco5/Apresentacao_Video_V3.pptx`: 20 slides no estilo do deck do Johny (6 novos feitos a partir dos moldes dele: histórico, do PKES ao BLE, documentos e CVEs, decomposição do RTT, controles, casos não testados), título com "Medição", resultados renumerados, sem "Gate" e com o slide final de reprodutibilidade e uso de IA. As notas do apresentador são as falas do roteiro. Validado com o `validate.py` da skill de PPTX e renderizado no DeckCraft.
- [x] **Simulação do vídeo** (pedido do Ricardo, 05/12): 20 min 53 s (Johny 9:49 com a voz neural Andrew; Ricardo 11:04 com a voz dele clonada localmente por XTTS-v2). Arquivo em `EC343E - Cybersecurity\Etapa 5\Simulacao_Video_v1.mp4` (fora do repo). **Margem curta: fica perto do mínimo de 20 min.** É só para medir o tempo; o vídeo entregue deve ser gravado pelos autores (ou declarar a voz sintética).

**Limpeza depois de 09/12:** a simulação do vídeo deixou ambientes Python, modelos de voz e áudios em `E:\work\pkes-video` (cerca de 11 GB) e modelos em `E:\work\hf-cache`. O `E:\work\pkes-video\LEIA-ME.md` explica como regenerar a simulação e lista exatamente o que apagar e o que manter (`HF_HOME` e `PIP_CACHE_DIR` agora apontam para o E:).

## Revisão externa (07/12/2026)

Um revisor sem contexto do projeto leu o artigo final. O que foi corrigido:
- [x] **H3:** pelo critério registrado ela foi sustentada (o RSSI acompanha o Relay B, não a chave); o texto dizia o contrário em três lugares.
- [x] **H2:** sustentada quanto ao tempo; quanto à distância, não refutada entre 0,52 e 2,24 m (não houve falha a testar).
- [x] **Distâncias:** o texto dizia "estimadas pelo operador, não medidas com trena", o que estava errado. Os autores confirmaram que foram medidas com trena, em linha reta, sobre a mesa. Corrigido no artigo, nas versões curtas (`paper/`), no roteiro, no PPTX, no `README`, no `LIMITATIONS.md` e em `data/`.
- [x] **Figura da bancada** (FigCraft, `figures/fig_bancada.*`), com os 12 cm do Relay B; **tabela das 137 campanhas** por conjunto; **M-19 e M-22** definidos na metodologia.
- [x] **Parâmetros BLE e ESP-NOW** na tabela de ferramentas (intervalo de 50 ms, latência 0, *supervision timeout* 2,56 s, MTU 256; canal 1).
- [x] **Limite de 160 ms:** o agregado de 1400 rodadas ficou marcado como descritivo (inclui o conjunto usado para escolher o valor); acrescentados os resultados a 0,52 e 0,99 m (0 de 500 honestas rejeitadas em cada).
- [x] **Varredura:** dito que há uma campanha por atraso, o que explica 1400 ≈ 1500 ms, 72 % < 90 % e 8/50 repetido; 1656 ms é indicativo.
- [x] **AUC:** o IC degenera com separação completa; o número operacional é o por rodada.
- [x] **Trechos BLE:** o desalinhamento das grades explica no máximo cerca de 50 ms por trecho; o restante não foi isolado.
- [x] **Escopo:** a chave sempre esteve ao alcance direto do verificador; o estudo mede custo de tempo, não extensão de alcance.
- [x] Contribuição 3 no passado; DOI da versão (10.5281/zenodo.24883672); linha "Dados e código" retirada do cabeçalho.
- Não feito, de propósito: condensar a parte inicial (itens obrigatórios da disciplina) e explicar a causa dos 280 ms (precisaria de experimento novo).
- [x] **Segunda leitura do revisor (07/12):** RSSI de −38 dBm rotulado como "conjunto na amostra" (8 campanhas); critério de validade das campanhas retransmitidas pelo *nonce* (as 3681 rodadas OK retransmitidas têm o *nonce* numa linha `CSVB`; são três, e não duas, as sessões inválidas com conexão direta); resultado das 6 campanhas com ESP-NOW em 2 dBm (300/300 OK, túnel ≈ 24 ms); potência BLE (+3 dBm, padrão, nunca alterada) na tabela de ferramentas; Modelo de Ameaça alinhado com a Seção X-D; resumo com "valor indicativo" e com a chave sempre ao alcance direto.
