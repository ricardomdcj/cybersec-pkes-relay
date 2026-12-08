# Roteiro do vídeo — Marco 5 (entrega em 09/12)

**O que o professor pediu (e-mail de 30/11):** vídeo de 20 a 25 minutos, no YouTube como **não listado**, apresentando todo o estudo de caso: histórico do caso, descrição do ataque ou abordagem, documentos comprobatórios (artigos, CVEs etc.), hipóteses e alguns casos sugeridos (ou não testados) e a análise do grupo, tirada do artigo. Junto, o link dos slides em PPTX.

**Ordem (07/12):** a análise causal passou para depois dos casos não testados, para o Ricardo apresentar do slide 7 ao 15 sem interrupção e o Johny fechar do 16 ao 20.

**Base:** `Apresentacao_Seminário_V2.pptx` (14 slides) e o artigo final (`artigo-final/artigo-final-pt.pdf`). O vídeo usa 20 slides: os 14 do seminário, ajustados, e **6 novos** (marcados com **NOVO**).

**Tempo previsto:** cerca de 23 min (Johny ≈ 12 min, Ricardo ≈ 11 min).

**Tempo medido na simulação final (06/12):** 22 min 08 s (Johny 11:27, Ricardo 10:41), com a voz do Ricardo clonada e ajustada e a do Johny sintética. Uma primeira simulação, antes dos trechos extras dos slides 5, 9, 11, 12, 16 (análise causal), 18 e 19, deu 19 min 15 s, abaixo do mínimo; por isso eles foram acrescentados. Depois da simulação, as falas dos slides 8, 10, 11, 12 e 17 cresceram com as correções da revisão de 07/12 (cerca de 40 s a mais), de modo que o total estimado fica perto de 22 min 50 s. Ao gravar, falem sem pressa e façam pausas nas trocas de slide; se ainda ficar curto, dá para estender os slides 9 (Fig. 7), 11 (curva da varredura) ou 16 (barreiras, na análise causal).

| # | Slide | Quem | Tempo | Item pedido pelo professor |
|---|---|---|---|---|
| 1 | Título | Johny | 0:30 | |
| 2 | **NOVO** Histórico do caso (linha do tempo) | Johny | 1:30 | Histórico do caso |
| 3 | O ataque no PKES clássico | Johny | 1:15 | Descrição do ataque |
| 4 | **NOVO** Do PKES às chaves digitais BLE | Johny | 1:00 | Descrição do ataque |
| 5 | **NOVO** Documentos comprobatórios (artigos e CVEs) | Johny | 1:30 | Documentos comprobatórios |
| 6 | Pergunta, RQs e hipóteses | Johny | 1:00 | Hipóteses |
| 7 | A bancada | Ricardo | 1:15 | Abordagem |
| 8 | Método | Ricardo | 1:15 | Abordagem |
| 9 | Resultado 1: +280 ms | Ricardo | 1:20 | Análise do grupo |
| 10 | **NOVO** Resultado 2: onde estão os 280 ms | Ricardo | 1:10 | Análise do grupo |
| 11 | Resultado 3: o limite de efetividade | Ricardo | 1:15 | Análise do grupo |
| 12 | Resultado 4: um limite apertado | Ricardo | 1:20 | Análise do grupo |
| 13 | Resultado 5: RTT, RSSI e falhas | Ricardo | 1:10 | Análise do grupo |
| 14 | **NOVO** Controles: o que funciona contra o relay | Ricardo | 1:15 | Análise do grupo |
| 15 | **NOVO** Casos sugeridos e não testados | Ricardo | 1:20 | Casos não testados |
| 16 | Análise causal | Johny | 1:20 | Análise do grupo |
| 17 | Respostas às RQs e hipóteses | Johny | 1:10 | Hipóteses |
| 18 | Limitações | Johny | 1:00 | |
| 19 | Contribuição e o que se generaliza | Johny | 1:00 | Análise do grupo |
| 20 | Reprodutibilidade, uso de IA e encerramento | Johny | 1:00 | |

**Dicas de gravação**
- Gravem cada slide em um trecho separado e juntem depois. Errou, regrava só aquele slide.
- Falem como numa conversa, não leiam. As falas abaixo são um guia: dá para trocar palavras, desde que os números fiquem certos.
- Ao subir no YouTube, escolham **Não listado**. Confiram o link numa aba anônima antes de mandar no SIGAA.
- O vídeo precisa dizer, em algum momento, que é tudo bancada: nenhum carro, celular ou dispositivo de terceiros (slides 1 e 7).

---

## Slide 1 — Título (Johny, 0:30)

**Na tela:** título do artigo ("Ataques de Retransmissão em Chaves Digitais BLE: Uma Medição Experimental Motivada pelo PKES Relay Attack"), nomes, UNIFEI.

**Fala:**
> E se o seu carro destravasse só porque alguém levou o sinal da sua chave até ele, sem quebrar senha nenhuma? É esse o ataque que a gente estudou. Eu sou o Johny, esse é o Ricardo, e nesse vídeo a gente conta a história desse ataque, o que já foi publicado sobre ele e o que a gente mediu numa bancada com quatro placas ESP32. Já adianto: nenhum carro de verdade foi atacado. Foi tudo em bancada, com equipamento nosso.

---

## Slide 2 — NOVO: Histórico do caso (Johny, 1:30)

**Na tela:** uma linha do tempo horizontal (é a Tabela "Linha do tempo do caso" do artigo):
- 1993: *distance bounding* (Brands e Chaum)
- 2007: relay contra cartões de pagamento (Drimer e Murdoch)
- 2011: relay em PKES: 10 modelos de 8 fabricantes, até 50 m (Francillon et al., NDSS)
- 2022: Tesla Model 3 por BLE a 67–69 m (Staat et al.); relay de enlace, +8 ms (Khan, NCC Group); CCC Digital Key 3.0 com UWB; furtos *keyless* no Brasil, técnica não confirmada
- 2023: *Phone Key* do Tesla (Xie et al., NDSS); furto por injeção no barramento CAN
- 2024–2025: Bluetooth 6.0 com *Channel Sounding*
- 2026: ADAC: quase metade de mais de 850 carros abríveis por relay; este estudo

**Fala:**
> Pra entender o caso, vale olhar a linha do tempo. A ideia de defesa é antiga: em 1993 já se propunha o *distance bounding*, que é medir o tempo de resposta pra provar que alguém está perto. Em 2007 o relay já tinha sido mostrado contra cartão de pagamento. O marco pro mundo automotivo é 2011: o Francillon e colegas abriram e ligaram dez modelos de carro, de oito fabricantes, com a chave a até 50 metros de distância. Aí vem a parte que motivou a gente: em 2022, o mesmo ataque aparece em chave digital por Bluetooth. Pesquisadores abriram um Tesla Model 3 com o celular do dono a quase 70 metros, e o NCC Group mostrou um relay que acrescentava só 8 milissegundos. No mesmo ano, a indústria publica o Digital Key 3.0 com UWB, que é justamente uma tentativa de medir distância. E a coisa não ficou no laboratório: em 2026, os testes do ADAC, o clube automobilístico alemão, encontraram quase metade de mais de 850 carros abríveis por relay. Ou seja: o problema foi descrito há uns 15 anos e continua aberto.

**Cuidado:** o número do ADAC vem de uma reportagem (fonte secundária). Se der, digam "segundo a imprensa especializada".

---

## Slide 3 — O ataque no PKES clássico (Johny, 1:15)

**Na tela:** o esquema do relay clássico (Fig. 1 do artigo): carro → Atacante B → Atacante A → chave, com o sinal LF de 125 kHz e a resposta UHF.

**Fala:**
> Como funciona o ataque no sistema clássico? Quando você encosta na maçaneta, o carro emite um sinal de baixa frequência, em torno de 125 kHz, que só alcança uns poucos metros. Se a chave responde, o carro conclui: ela está perto, pode abrir. O ponto fraco está aí: o carro não mede a distância, ele deduz a distância porque a chave respondeu. Aí entram dois atacantes. Um fica perto do carro e captura esse sinal. O outro fica perto da chave, por exemplo do lado de fora da sua casa, e reemite o sinal. A chave responde achando que o carro está ao lado, e o carro abre. Repara que ninguém quebrou criptografia nem clonou a chave. A resposta é legítima, quem fez a conta foi a chave de verdade. O que se falsifica é a distância. E isso é diferente de *replay*: no *replay*, o atacante grava e reenvia depois; no relay, ele leva a mensagem ao vivo.

---

## Slide 4 — NOVO: Do PKES às chaves digitais BLE (Johny, 1:00)

**Na tela:** à esquerda, chave física LF/UHF; à direita, celular como chave (BLE). No meio: "mesma premissa: proximidade inferida, não medida". Abaixo: "o que testamos: um desafio–resposta BLE (GATT) com HMAC".

**Fala:**
> Hoje muita chave virou celular, o chamado *phone-as-a-key*, e a conversa entre carro e chave passa por Bluetooth Low Energy. Só que a premissa continua a mesma: se a chave respondeu pelo rádio, ela deve estar perto. Por isso a gente escolheu estudar o ataque em BLE. Reproduzir o clássico, em 125 kHz, exigiria rádio definido por software e uma bobina dedicada, que a gente não tinha. Já o ESP32 fala BLE nativamente. Então o PKES clássico fica como motivação, e o experimento é em BLE: o verificador manda um desafio, a chave responde com uma assinatura, um HMAC, e a gente mede o que acontece quando dois relays carregam essa conversa.

---

## Slide 5 — NOVO: Documentos comprobatórios (Johny, 1:30)

**Na tela:** duas colunas.
- **Artigos e relatórios:** Francillon et al. (NDSS 2011), Staat et al. (ACM WiSec 2022), Khan (NCC Group 2022, não revisado por pares), Xie et al. (NDSS 2023), Bianchi et al. (SoK, USENIX VehicleSec 2025), ataques a UWB (Singh 2021, Leu 2022, Anliker 2023).
- **Registros de vulnerabilidade:** nenhum CVE cobre o relay BLE (consulta na NVD em 08/11/2026). CVE-2020-15912: relay **NFC** com o cartão-chave do Tesla Model 3 (outro meio). CVE-2018-16806: Tesla Model S, clonagem por cifra fraca (não é relay). CWE e CVSS: não se aplicam. CAPEC-94 (*Adversary in the Middle*): só aproximação.
- Rodapé: "busca no OpenAlex: 86 registros → 7 incluídos, mais 6 por *snowballing*".

**Fala:**
> Que evidências existem? A gente fez uma busca sistemática no OpenAlex: de 86 registros, sete entraram, e mais seis vieram das referências deles. Os principais estão aqui. O Francillon é o trabalho fundador. O Staat e o relatório do NCC Group mostram o ataque funcionando em Bluetooth contra um Tesla. O Xie mostra uma variante mais sofisticada contra o *Phone Key*. E tem uma linha de trabalhos mostrando que até o UWB, que deveria resolver o problema, pode ser enganado. Aí vem a pergunta: tem CVE? E a resposta é interessante: não tem CVE pro relay em BLE. Faz sentido: CVE é pra defeito num produto e numa versão, e o relay explora uma propriedade do protocolo, uma decisão de projeto. Os dois CVEs mais próximos que a gente achou são de outro meio, o NFC, ou de outro ataque, a clonagem por cifra fraca. Então a gente não força um CVE onde ele não cabe. E uma ressalva importante: tudo isso são provas de conceito. Furto real em grande escala por relay BLE não está comprovado nessas fontes. Sobre a busca: dos 86 registros, 54 saíram já pelo título, a maioria sobre redes mesh Bluetooth, que usam a palavra relay em outro sentido. Sobraram 28 resumos, 8 eram elegíveis e 7 entraram. E todas as referências foram conferidas na fonte original, pelo DOI ou pela página do evento.

---

## Slide 6 — Pergunta, RQs e hipóteses (Johny, 1:00)

**Na tela:** (slide 3 do seminário) a pergunta central, RQ1–RQ3 e H1–H3.

**Fala:**
> Com isso, a nossa pergunta foi: em que condições de atraso e distância um relay BLE feito com dois ESP32 mantém a autenticação, e quanto um limite de tempo atrapalha esse relay? A gente quebrou em três perguntas. RQ1: quanto o relay custa em tempo, e se ele autentica. RQ2: em que ponto ele para de funcionar, pela distância ou pelo tempo. RQ3: que sinal denuncia o relay, o tempo de resposta ou a intensidade do sinal. E levamos três hipóteses pra testar. H1: o atraso extra é o que denuncia o relay. H2: a falha vem do limite de tempo, não da distância. H3: a intensidade do sinal, o RSSI, não ajuda a detectar. Agora o Ricardo mostra como a gente mediu isso.

---

## Slide 7 — A bancada (Ricardo, 1:15)

**Na tela:** (slide 4 do seminário) as quatro placas, a região tracejada não confiável e o *baseline* pontilhado. Se possível, a Fig. 3 do artigo: os três layouts, com o Relay B a 12 cm do carro.

**Fala:**
> Valeu, Johny. Com quatro placas baratas, a gente montou um carro, uma chave e dois atacantes. Cada placa é uma CYD, que é basicamente um ESP32 com uma telinha. Uma faz o papel da chave, outra faz o carro, que a gente chama de verificador, e as outras duas são os relays, A e B, que conversam entre si por ESP-NOW. O verificador manda pra chave um número aleatório de 16 bytes, o *nonce*, e a chave responde com um HMAC-SHA256 desse número, feito com um segredo que os dois compartilham. Quem cronometra é um relógio só, o do verificador, com resolução de 1 microssegundo. E ele só autentica se a assinatura estiver certa e chegar em até 2 segundos. Pra ter referência, a gente também mediu a chave ligada direto no verificador, sem relay. E reforçando: é bancada fechada, equipamento nosso, segredo de bancada sem valor fora dela.

**Onde apontar:** os quatro blocos; a região tracejada (Relay A, Relay B e o túnel); a seta pontilhada do *baseline*.

---

## Slide 8 — Método (Ricardo, 1:15)

**Na tela:** (slide 5 do seminário) desenho e estatística. Atualizar: "10 a 28 campanhas por condição".

**Fala:**
> Cinquenta medições seguidas não valem por cinquenta, valem por uma. Explico: uma campanha são 50 rodadas, e cada rodada é um desafio com a resposta. Só que as rodadas de uma campanha se parecem demais, porque caem na mesma fase da conexão Bluetooth. Se a gente contasse cada uma como independente, ia parecer muito mais evidência do que tem. Então a unidade de análise é a campanha. No total foram 137 campanhas válidas, 6850 rodadas, em três distâncias medidas com trena, 0,52, 0,99 e 2,24 metros, alternando com e sem relay, e cada campanha começando num instante aleatório. E pra garantir que o verificador estava falando mesmo com o relay, a gente confere o *nonce*: toda rodada com relay aparece também no registro do Relay B. Os intervalos de confiança vêm de reamostrar campanhas, o *bootstrap*, e o tamanho do efeito é o delta de Cliff, que vai de menos 1 a 1: 1 quer dizer que os grupos não se misturam. Um ponto que a gente declara: o plano era ter 30 campanhas por condição, e a gente ficou com 10 em duas distâncias e 28 na terceira. Isso dá pra enxergar efeitos grandes, como o do relay, mas não diferenças pequenas.

---

## Slide 9 — Resultado 1: o relay acrescenta cerca de 280 ms (Ricardo, 1:20)

**Na tela:** (slide 6 do seminário) +280 ms, IC, δ = 1,00, tabela por distância. Se possível, a Fig. 7 do artigo (medianas por campanha).

**Fala:**
> O relay deixa a resposta uns 280 milissegundos mais lenta. Sem relay, a resposta leva uns 79 ms; com relay, uns 359. A 2,24 metros, com 28 campanhas de cada lado, o acréscimo foi de 279,5 ms, com intervalo de confiança de 262 a 297. E o delta de Cliff deu 1: nenhuma campanha com relay se mistura com as sem relay. Por distância, deu 281 a 0,52 m, 289 a 0,99 m e 280 a 2,24 m, e os intervalos se sobrepõem. Até 2,24 metros, a gente não viu a distância mudar esse custo. Mas atenção ao que isso quer dizer: com dez campanhas por lado, a gente só conseguiria enxergar uma diferença de uns 68 ms pra cima. Então não dá pra dizer que a distância não tem efeito nenhum, só que não apareceu um efeito maior que isso. E como o limite do verificador é de 2 segundos, todas as rodadas com relay foram autenticadas. Repara também na figura: cada ponto é a mediana de uma campanha. Os pontos de uma mesma configuração se espalham, porque cada campanha cai numa fase diferente da conexão Bluetooth. Mesmo assim, a variação típica das rodadas honestas fica entre uns 20 e 30 milissegundos, e o relay soma 280. Por isso a separação é tão clara.

---

## Slide 10 — NOVO: Resultado 2: onde estão os 280 ms (Ricardo, 1:10)

**Na tela:** uma barra empilhada ou a Tabela 15 do artigo (2,24 m, 28 campanhas): verificador ↔ Relay B **156 ms**; túnel ESP-NOW **24,5 ms**; Relay A ↔ chave **207 ms**. Comparação: enlace direto honesto ≈ 78 ms.

**Fala:**
> Esse foi um ponto que o professor pediu no parecer: separar de onde vem o atraso. Cada relay registra quanto tempo ele levou entre receber o desafio e devolver a resposta. Com esses dois tempos, dá pra quebrar cada rodada em três pedaços sem precisar sincronizar relógios. O resultado: o túnel ESP-NOW entre os relays custa só uns 25 ms, e quase não varia. O grosso está nos dois enlaces Bluetooth que o relay acrescenta: uns 156 ms do lado do carro e uns 207 do lado da chave, contra uns 78 do enlace direto. Parte disso é esperar o próximo evento da conexão, porque as duas conexões do relay não estão alinhadas. Só que isso explica no máximo uns 50 ms por enlace, e não os 80 a 130 a mais que a gente viu. O resto provavelmente é processamento dentro das placas, que a gente não separou do tempo de rádio. Por isso os 280 ms descrevem esta implementação, e não o mínimo de um relay. E a reconexão não entra, porque as rodadas correm com a conexão já aberta.

---

## Slide 11 — Resultado 3: o limite de efetividade (Ricardo, 1:15)

**Na tela:** (slide 7 do seminário) a curva da varredura, 1,65 s e "atraso + RTT do relay > 2 s".

**Fala:**
> Quanto atraso extra o relay aguenta antes de falhar? Pra descobrir, a gente fez o Relay B segurar cada desafio de propósito, por um tempo D, e foi aumentando. A conta é simples: o relay funciona enquanto D mais o tempo normal do relay fica abaixo dos 2 segundos do verificador. Com o relay levando 358,6 ms, a previsão era falhar perto de 1641 ms. Na medição, o sucesso cai abaixo de 50% entre 1650 e 1675 ms, e interpolando dá 1656. Previsto e medido bateram. A lição: o limite de tempo do verificador é o orçamento do atacante. Quanto mais folgado o limite, mais fácil pro relay. Só um cuidado: foi uma campanha por atraso, por isso a curva não é perfeitamente decrescente; tem 72% em 1600 e 90% em 1625, e o 1656 é só um valor indicativo. Um detalhe que a gente conferiu: as respostas que chegam atrasadas não decidem nada. Ou o Relay B já recebeu o desafio seguinte e descarta a resposta velha, foram 32 descartes na campanha de 1750 milissegundos, ou ela chega ao verificador e ele também descarta. Nenhuma campanha da varredura teve uma assinatura errada: o relay só perde por tempo.

---

## Slide 12 — Resultado 4: e um limite apertado? (Ricardo, 1:20)

**Na tela:** (slide 8 do seminário) a sequência 150 ms → teste independente → 160 ms → replicação; a curva de operação.

**Fala:**
> Então basta apertar o limite? Um limite apertado pega o relay, mas também pode barrar o dono. A gente fez isso com cuidado. Primeiro escolheu 150 ms olhando os dados. Aí testou em campanhas novas, e uma rodada honesta levou 150,6 ms: o 150 falhou. Aí a gente fixou 160 ms antes de gravar uma replicação, com 10 campanhas de cada lado. Resultado: nenhuma das 500 rodadas honestas foi rejeitada, a maior levou 143 ms, e 13 das 500 rodadas com relay passaram, 2,6%. Só esse número da replicação vale como teste. Somando as 28 campanhas a 2,24 metros, que incluem as que a gente usou pra escolher o 160, dá zero honestas rejeitadas e 1,9% com relay aceitas, mas isso é só descrição. E nas outras duas distâncias, em que a resposta honesta é um pouco mais lenta, o 160 também não rejeitou nenhuma das 500 rodadas honestas. O problema é que os tempos se sobrepõem, entre uns 107 e 150 ms, então nenhum limite único zera os dois erros. O limite estreita o ataque, mas não elimina. E a margem sobre a maior rodada honesta é de só uns 9 ms. E de onde vêm essas rodadas com relay que passam abaixo de 160? De poucas campanhas: em cada conjunto, duas campanhas responderam por todas elas, e as outras oito não tiveram nenhuma rodada abaixo de 164 milissegundos. A rodada com relay mais rápida levou 107. A gente acha que é efeito da fase da conexão, mas a causa não foi isolada, e isso está dito no artigo.

---

## Slide 13 — Resultado 5: RTT, RSSI e falhas (Ricardo, 1:10)

**Na tela:** (slide 9 do seminário) RTT AUC 1,00; RSSI −56 × −46 dBm; o Relay B a 12 cm do carro.

**Fala:**
> E o sinal de rádio, denuncia o relay? O tempo de resposta separa os dois grupos por completo, o que era esperado com 280 ms a mais. O RSSI, a intensidade do sinal, também separa: uns −56 dBm direto e −46 com relay. Parece ótimo, mas o motivo é a geometria. Com relay, o verificador está conversando com o Relay B, a 12 centímetros dele, e não com a chave, a 2,24 metros. O RSSI diz com quem o verificador está falando; ele não detecta o relay. Pra testar direito, precisaria de um layout com relay e chave à mesma distância do carro. Um último dado: quando os relays mandavam em *broadcast*, sem confirmação, 11 de 150 rodadas se perderam. Em *unicast*, com confirmação, nenhuma. E o que isso diz sobre as defesas?

---

## Slide 14 — NOVO: Controles: o que funciona contra o relay (Ricardo, 1:15)

**Na tela:** a Tabela "Controles, causa tratada e evidência de eficácia" do artigo, resumida em 5 linhas:
- Prova de proximidade (UWB, *Channel Sounding*, *distance bounding*): trata a **causa**; literatura; não testado aqui
- Limite de RTT (160 ms): trata o **sintoma**; **medido**: 0/500 honestas rejeitadas, 2,6% das retransmitidas aceitas
- Limite de tempo menor: **sintoma**; **medido**: orçamento = limite − RTT
- Limiar de RSSI: **sintoma**; **medido**: confundido pelo layout
- PIN para dirigir, bolsa de Faraday: tratam a **consequência** ou a **pré-condição**; não avaliados

**Fala:**
> Com esses números, dá pra avaliar as defesas. A pergunta é: o controle ataca a causa, que é o carro nunca medir de verdade a distância da chave, ou só o sintoma? Só uma família ataca a causa: medir a distância de verdade, com UWB, com o *Channel Sounding* do Bluetooth 6 ou com *distance bounding*. Isso a gente não testou, o ESP32 não tem esse hardware, e a literatura mostra que até essas medições podem ser atacadas. O resto trata sintoma. O limite de tempo de resposta a gente mediu: ajuda, mas deixa passar 2,6%. Apertar o *timeout* do verificador diminui o orçamento do atacante, mas tem que respeitar a cauda das respostas honestas. E o RSSI, na nossa bancada, não serviu. Já o PIN pra dirigir e a bolsa de Faraday não tratam a causa: um evita a consequência, o outro tira a chave do alcance. Funcionam, mas dependem do usuário.

---

## Slide 15 — NOVO: Casos sugeridos e não testados (Ricardo, 1:20)

**Na tela:** lista "o que não testamos e o que esperamos":
- Chave em **smartphone** real (pilha Bluetooth com latência própria)
- Relay de **camada de enlace** (como o do NCC, +8 ms) e relay **analógico** de camada física (≈30 ns)
- **Criptografia de enlace** (pareamento): um relay GATT como o nosso não atravessa
- **Distâncias maiores**: a fronteira de falha não foi alcançada; o modelo estima o alcance do túnel entre 50 m e 2,3 km (estimativa, não medição)
- **PHY 2M e Coded** do BLE 5 (o verificador só faz 1M)
- **Layout com relay e chave à mesma distância** do carro (teste justo do RSSI)
- **UWB / Channel Sounding** contra o relay

**Fala:**
> O professor pediu pra gente falar do que não foi testado, e isso é importante pra não esticar a conclusão. Primeiro, a nossa chave é um ESP32, não um celular; um celular tem a própria pilha Bluetooth, com outra latência. Segundo, o nosso relay é de aplicação, ele termina duas conexões e as junta. Relays mais sofisticados, como o de enlace do NCC, que acrescenta 8 ms, ou o analógico, de nanossegundos, são bem mais rápidos, e os nossos 280 ms não dizem nada sobre eles. Terceiro, com criptografia de enlace o nosso relay nem funcionaria, porque cada relay teria que parear. Quarto, distância: a gente não chegou na distância de falha. Um cálculo com o *datasheet* sugere que o túnel alcançaria de 50 metros a uns 2 km, mas é modelo, não medição. E faltam o teste justo do RSSI, os outros modos de rádio do BLE 5 e testar o relay contra UWB. Cada um desses é um próximo experimento. Johny, e por que esse problema continua aberto há tanto tempo?

---

## Slide 16 — Análise causal (Johny, 1:20)

**Na tela:** (slide 10 do seminário) causa imediata, causa raiz, Ishikawa ou árvore causal; impacto comprovado × potencial.

**Fala:**
> Valeu, Ricardo. Pra responder isso, a gente separou causa imediata de causa raiz. A causa imediata é o carro aceitar uma resposta válida que chegou por um caminho mais longo. Mas a causa raiz é de projeto: o requisito "a chave tem que estar perto" não é verificável, porque não existe nenhuma prova de proximidade ligada à decisão de abrir. É uma falha sistêmica, não um erro do usuário. Mesmo quem faz tudo certo pode ser atacado se a chave estiver ao alcance. Também separamos o que está comprovado do que é só potencial. Comprovado: abrir e ligar o carro, em provas de conceito de outros autores. Potencial: furto em larga escala por relay BLE, perda financeira, fechaduras de casa. Isso as fontes não estabelecem, e a gente não afirma. E as barreiras? A autenticação criptográfica existia e funcionou, mas não foi feita pra isso: o segredo nunca é violado. O limite de tempo existia, mas era folgado no produto avaliado pelo NCC Group. E o RSSI, que alguns carros usam como filtro, é contornado amplificando o sinal. Ou seja, as barreiras que existiam não tratam a causa raiz.

---

## Slide 17 — Respostas às RQs e hipóteses (Johny, 1:10)

**Na tela:** (slide 12 do seminário) RQ1 respondida; RQ2 parcial; RQ3 respondida; H1 sustentada; H2 sustentada no tempo e não refutada na distância; H3 sustentada pelo critério registrado.

**Fala:**
> Voltando às três perguntas. RQ1: o relay custa uns 280 ms e autentica todas as rodadas. Respondida, e H1 se sustenta. RQ2: o relay para de funcionar pelo tempo, quando o atraso passa de uns 1650 ms, com o limite de 2 segundos. A distância de falha não foi alcançada e o modo de rádio não foi testado, então a resposta é parcial: H2 se sustenta quanto ao tempo e, quanto à distância, não foi refutada até 2,24 metros. RQ3: o tempo de resposta separa os grupos, mas um limite único ainda deixa passar 2,6%; e o RSSI não detecta o relay, só a posição das placas. Pelo critério que a gente registrou, isso sustenta H3: o RSSI acompanha o Relay B, e não a chave.

---

## Slide 18 — Limitações (Johny, 1:00)

**Na tela:** (slide 11 do seminário) atualizar "10 a 28 campanhas por condição".

**Fala:**
> Tudo isso vale pra nossa bancada e pro mecanismo, não pra um produto. As limitações principais: o relay é de aplicação, sem criptografia de enlace; a chave é um emulador, não um celular; as distâncias vão até 2,24 metros, com a chave sempre ao alcance direto do carro; o número de campanhas ficou abaixo do planejado, de 10 a 28 por condição; a ordem foi alternada, não sorteada; e só um modo de rádio. O professor apontou essas mesmas fraquezas no parecer, e a gente as colocou no artigo junto de cada resultado que elas afetam. No artigo, essas ameaças estão organizadas em quatro grupos: validade interna, como a ordem e a fase das campanhas; validade externa, como o emulador no lugar do celular; validade de construção, como a chave sempre ao alcance direto e o RSSI; e validade de conclusão, como o número de campanhas. E cada limitação aparece também junto do resultado que ela afeta, não só no fim.

---

## Slide 19 — Contribuição e o que se generaliza (Johny, 1:00)

**Na tela:** (slide 13 do seminário) três contribuições; "generaliza: o mecanismo; específico: os números".

**Fala:**
> O ataque já era conhecido. O que a gente entrega de novo é a medição. São três coisas: um protocolo de medição reprodutível, um conjunto de dados com a condição sem relay como referência, e a caracterização do orçamento de latência do relay. E o que dá pra levar pra fora da bancada? O mecanismo: o relay falsifica distância, não identidade, então criptografia sozinha não resolve; o limite de tempo do verificador é o orçamento do atacante; e o RSSI reflete com quem o verificador conversa. Já os números, 280 ms, 160 ms, 1650 ms, são desta bancada e não se transferem pra um carro ou um celular. Uma consequência prática: quem projeta o verificador deveria escolher o limite de tempo olhando a distribuição das respostas honestas, e não por convenção, porque esse limite é justamente o orçamento do atacante. E a reprodutibilidade faz parte da contribuição: os planos das campanhas de teste e de replicação foram registrados no repositório antes de as campanhas serem gravadas.

---

## Slide 20 — Reprodutibilidade, uso de IA e encerramento (Johny, 1:00)

**Na tela:** (slide 14 do seminário, atualizado) link do repositório; "licença MIT, 568 arquivos com SHA-256, scripts que reproduzem a análise, dicionário dos dados"; "Uso de IA generativa: Claude (Anthropic), declarado no artigo"; agradecimento.

**Fala:**
> Tudo o que a gente mostrou está num repositório público, com licença MIT: o *firmware* das quatro placas, os registros brutos, os *scripts* de análise e o artigo. Cada arquivo de dados tem uma soma SHA-256 pra conferir que nada foi alterado, e rodando os *scripts* sai exatamente o que está publicado. Seguindo o guia da UNIFEI, a gente declara que usou a ferramenta de IA Claude, da Anthropic, pra escrever código, calcular estatísticas e redigir o texto. As medições foram feitas por nós, na bancada, e a ferramenta não gerou nem alterou dado nenhum. A revisão e a responsabilidade pelo conteúdo são nossas. Obrigado pela atenção, e obrigado, professor Otávio, pelo acompanhamento ao longo do semestre.

---

# Perguntas que o vídeo deve deixar respondidas

1. **Por que 2,6% das retransmitidas passam em 160 ms, se o relay soma 280 ms?** O RTT mínimo das retransmitidas foi de 107,4 ms, numa cauda rápida concentrada em poucas campanhas (numa de replicação, 8 de 50 rodadas abaixo do limite). É compatível com a fase da conexão, **mas a causa não foi isolada**. Por isso nenhum limite único elimina os dois erros.
2. **Dez campanhas é pouco?** É, e está declarado. Só afirmamos efeitos grandes; a diferença mínima detectável com 10 por lado é de cerca de 68 ms.
3. **Funciona em carro real?** Não afirmamos. Vale para a bancada e o mecanismo.
4. **A chave estava fora do alcance do carro?** Não. Até 2,24 m a chave esteve sempre ao alcance direto do verificador. O estudo mede quanto tempo o relay custa, não quanto ele estende o alcance.

# Ajustes nos slides para o vídeo (T31)

- Criar os 6 slides novos (2, 4, 5, 10, 14 e 15), com o conteúdo de "Na tela" acima.
- Slide 8 (antigo 5) e slide 18 (antigo 11): "10 a 28 campanhas por condição" (o 11 já foi corrigido; conferir a nota do 5).
- Slide 1: o título novo, com "Medição Experimental".
- Slide 20 (antigo 14): tirar a lista de pendências do Marco 5 (hashes, IA e prazos já foram resolvidos) e pôr repositório, hashes e a linha de uso de IA.
- Renumerar as notas do apresentador.
