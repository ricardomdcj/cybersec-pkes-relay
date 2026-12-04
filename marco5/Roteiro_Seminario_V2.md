# Roteiro do seminário — Marco 5 (revisão final, 30/11)

Base: `Apresentacao_Seminário_V2.pptx` (14 slides, notas do apresentador incluídas).
Tempo previsto: ≈ 14 min (Johny ≈ 7 min, Ricardo ≈ 6,5 min).

| Slides | Quem | Tempo |
|---|---|---|
| 1, 2, 3 | Johny | 30 s + 50 s + 50 s |
| **4, 5, 6, 7, 8, 9** | **Ricardo** | 60 + 60 + 70 + 70 + 70 + 60 s |
| 10, 11, 12, 13, 14 | Johny | 70 + 60 + 60 + 60 + 50 s |

---

# PARTE DO JOHNY (resumo — âncoras)

**Slide 1 — Título (30 s).** Gancho: "E se o carro destravasse só porque alguém levou o sinal da chave até ele?" Apresentar a dupla e a disciplina; não ler o subtítulo. Mensagem: *medimos em bancada quanto atraso um relay BLE causa e quanto atraso a autenticação tolera; nenhum carro real.* Passa: "Para entender o que medimos, primeiro o problema."

**Slide 2 — Problema (50 s).** O carro não mede distância: conclui que a chave está perto porque ela respondeu. Dois rádios (um junto ao carro, outro junto à chave) levam as mensagens ao vivo. Nada de quebrar criptografia ou clonar chave: *o que se falsifica é a distância.* Relay ≠ replay. Passa: "Qual pergunta queremos responder?"

**Slide 3 — Pergunta (50 s).** Ler só a pergunta central, devagar; uma frase por RQ (RQ1 custo em tempo, RQ2 onde para de funcionar, RQ3 que sinal denuncia). H1–H3 de passagem. Passa para o Ricardo: "Como medimos? Com quatro placas e uma bancada."

*(Ricardo assume no slide 4. Ao final do slide 9, passa para o Johny.)*

**Slide 10 — Análise causal (70 s).** Causa imediata: o carro aceita uma resposta válida retransmitida. Causa raiz: "chave próxima" não é verificável (falta distance bounding); falha sistêmica, não erro do usuário. Impacto comprovado = provas de conceito de outros autores (Francillon 50 m; Staat, Tesla a 67–69 m; Khan, eficaz até 80 ms). Furto real em escala: não estabelecido nas fontes.

**Slide 11 — Limitações (60 s).** Valem para a bancada e o mecanismo, não para um produto. Parar em relay GATT e chave emulada.

**Slide 12 — Respostas (60 s).** RQ1 respondida (+280 ms, 100% autenticadas). RQ2 parcial (falha pelo limite de tempo, ≈1656 ms; distância e PHY não alcançados/avaliados). RQ3 respondida (RTT separa; RSSI não detecta). H1 e H2 sustentadas, H3 não.

**Slide 13 — Contribuição (60 s).** Protocolo reprodutível, dados com controle sem relay, caracterização do orçamento de latência (≈1650 ms com limite de 2 s). Próximos passos: só os três primeiros.

**Slide 14 — Prontidão (50 s).** Repositório público MIT, hashes, script que reproduz a análise. Pendências: regenerar hashes, fechar a parte do Marco 5 até 07/12, incluir a diretriz de IA da UNIFEI. "Pronto com correções menores." Agradecer e abrir para perguntas.

---

# PARTE DO RICARDO (completa)

**Entrada (5 s), logo após o slide 3:** "Valeu, Johny! Agora eu mostro como a gente montou a bancada, como mediu e o que encontrou."

---

## Slide 4 — A bancada (≈ 60 s)

**Gancho:** "Com quatro placas baratas, a gente montou um carro, uma chave e dois atacantes."

**Fala:**
> ==Cada placa é uma CYD, que é basicamente um ESP32 com uma telinha. Uma faz o papel da chave, outra faz o carro, que a gente chama de verificador, e as outras duas são os relays, A e B, que se falam por ESP-NOW. O verificador manda pra chave um número aleatório de 16 bytes, o nonce, e a chave responde com uma assinatura desse número, um HMAC-SHA256, feita com um segredo que os dois compartilham. E quem cronometra tudo é um relógio só, o do próprio verificador==, com precisão de 1 microssegundo, ==e ele só autentica se a assinatura estiver certa e a resposta chegar em até 2 segundos. Pra ter uma referência, a gente também mediu a chave ligada direto no verificador, sem relay nenhum.==

**Onde apontar:** seguir a linha dos quatro blocos; marcar com a mão a região tracejada (não confiável: Relay A, Relay B e o túnel); depois a seta pontilhada do baseline.

**Frases de apoio:**
- "Como o relógio é um só, a gente não precisa sincronizar as placas."
- "Se não chegou resposta, isso conta como falha. A gente nunca joga rodada fora."
- Escopo ético em uma frase: "É tudo bancada fechada, equipamento nosso, nenhum carro real."

**Passa:** "Com a bancada pronta, como a gente organizou o experimento?"

**Se perguntarem:** *O relay atravessa criptografia de enlace?* Não. Por isso a autenticação fica na camada de aplicação, com o HMAC. Isso é uma limitação, que o Johny mostra no slide 11.

---

## Slide 5 — Método (≈ 60 s)

**Gancho:** "Cinquenta medições seguidas não valem por cinquenta: valem por uma."

**Fala:**
> ==Uma campanha é uma sequência de 50 rodadas, e cada rodada é um desafio com a sua resposta.== O ponto é que as rodadas de uma mesma campanha se parecem demais entre si, porque compartilham a mesma fase da conexão BLE. Se a gente contasse cada uma como independente, ia parecer que tem muito mais evidência do que tem de verdade. ==Por isso a unidade de análise é a campanha, e não a rodada. No total foram 137 campanhas válidas, 6850 rodadas, em três distâncias, 0,52, 0,99 e 2,24 metros, alternando com e sem relay e com um início aleatório.== Pros intervalos de confiança, a gente reamostrou as campanhas, o bootstrap, e pro tamanho do efeito usou o delta de Cliff: ele vai de menos 1 a 1, e 1 quer dizer que os dois grupos não se misturam.

**Onde apontar:** coluna da esquerda (desenho), coluna da direita (estatística). Não detalhar fórmulas.

**Se precisar explicar rápido:** Mann-Whitney compara duas distribuições sem supor a forma dos dados. Wilson é o intervalo para proporções. Holm corrige comparações múltiplas.

**Passa:** "E o que apareceu? Primeiro, quanto o relay custa."

**Se perguntarem:** *Por que só 8 a 10 campanhas por condição?* O plano pedia 30 ou mais. Pra detectar uma diferença de 25 ms, a gente precisaria de uns 73 por grupo. Com o que temos, só dá pra enxergar efeitos grandes, e isso está declarado como limitação.

---

## Slide 6 — Resultado 1: o relay acrescenta ≈ 280 ms (≈ 70 s)

**Gancho:** "O relay deixa a resposta 280 milissegundos mais lenta, muito mais que a oscilação normal."

**Fala:**
> ==Sem relay, a resposta leva uns 79 milissegundos. Com relay, uns 359. Ou seja, o relay acrescenta cerca de 280 ms, 279,5 a 2,24 metros, com intervalo de confiança de 262 a 297.== ==E o delta de Cliff é 1,00: nenhuma campanha sem relay se mistura com as campanhas com relay.== Olhando por distância, dá 281 a 0,52 m, 289 a 0,99 e 279 a 2,24, e os intervalos se sobrepõem. ==Então, até 2,24 metros, a distância não mudou o custo. E como o limite do verificador é de 2 segundos, todas as rodadas com relay em unicast foram autenticadas.==

**Onde apontar:** primeiro o número grande (+280 ms), depois o intervalo e o δ, depois a tabela por distância.

**Ressalva em voz alta (obrigatória):**
> Mas vale uma ressalva: esse overhead positivo já era esperado, porque o relay soma mais um salto BLE e o túnel. O que a gente ganha é saber a ordem de grandeza. E as distâncias foram estimadas pelo operador, não medidas com trena.

**Passa:** "Se o relay custa 280 ms, até quanto atraso ele aguenta?"

**Se perguntarem:** *E distâncias maiores?* Não foram avaliadas. O que a gente afirma vale até 2,24 m.

---

## Slide 7 — Resultado 2: o limite de efetividade (≈ 70 s)

**Gancho:** "Quanto atraso extra o relay suporta antes de falhar? Cerca de 1,65 segundo."

**Fala:**
> ==Aqui a gente fez o Relay B atrasar a resposta de propósito, pra ver em que ponto a autenticação cai. A lógica é simples: o relay funciona enquanto o atraso injetado, somado ao tempo normal do relay, fica abaixo dos 2 segundos do verificador. Com o RTT do relay em 358,6 ms, a conta dava falha perto de 1641 ms. Na medição, o sucesso cai abaixo de 50% entre 1650 e 1675, e interpolando dá 1656. Previsto e medido bateram. Na prática, o limite de tempo do verificador é o orçamento de latência do atacante: quanto menor o limite, mais apertado fica pro relay.==

**Onde apontar:** o número 1,65 s e a frase "atraso + RTT honesto > 2 s".

**Ressalva em voz alta:**
> Só um cuidado: foi uma campanha por atraso, então a curva não é monotônica, tem 72% em 1600 ms e 90% em 1625. Isso é efeito da fase da conexão. E a mediana de RTT considera só as rodadas que foram respondidas.

**Passa:** "Então bastaria um limite de tempo apertado? Vamos ver."

**Se perguntarem:** *Vale pra um carro real?* Não. Vale pra bancada e pro mecanismo, não pra um produto.

---

## Slide 8 — Resultado 3: e um limite apertado? (≈ 70 s)

**Gancho:** =="Um limite apertado pega o relay, mas também pode barrar o dono."==

**Fala (conte na ordem em que aconteceu, da esquerda para a direita):**
> ==Começamos com T igual a 150 ms, escolhido olhando a amostra. No teste independente, uma rodada honesta levou 150,6 ms e foi rejeitada: o 150 falhou. Aí a gente fixou T em 160 ms antes da replicação, com 10 campanhas de cada lado. O resultado: 0 de 500 rodadas honestas rejeitadas, com a maior delas em 143,3 ms, e 2,6% das rodadas com relay aceitas, 13 de 500, intervalo de 1,5 a 4,4%. Nas 28 campanhas a 2,24 metros, foi 0 de 1400 honestas rejeitadas e 1,9% com relay aceitas, 26 de 1400. Os tempos das honestas e das com relay se sobrepõem entre uns 107 e 150 ms, então nenhum limite único elimina os dois erros. Um limite estreita o ataque, mas não elimina, e a margem sobre a maior honesta é de só uns 9 ms.==

**Números para ter na ponta da língua:** 0/500 · 13/500 = 2,6% (IC 1,5–4,4%) · 0/1400 · 26/1400 = 1,9% · maior honesta 143,3 ms · margem ≈ 9 ms.

**Passa:** "E o sinal de rádio, o RSSI? Será que ele denuncia o relay?"

**Se perguntarem:**
- *Por que não usar 150 ms?* Porque uma rodada honesta levou 150,6 ms no teste independente.
- *Se o relay soma 280 ms, por que 2,6% das retransmitidas passam em 160 ms?* (pergunta difícil, ver "Perguntas difíceis" abaixo)

---

## Slide 9 — Resultado 4: RTT e RSSI, RQ3 (≈ 60 s)

**Gancho:** =="O sinal de rádio parecia denunciar o relay, mas só denunciava a posição das placas."==

**Fala:**
> ==O RTT separa os dois grupos por completo, AUC de 1,00, o que já era esperado, porque o relay soma 280 ms. O RSSI, que é a intensidade do sinal recebido, também separa: uns menos 56 dBm direto e menos 46 com relay.== ==Só que o motivo é geométrico. Com o relay, o verificador está falando com o Relay B, a 12 centímetros dele, e não com a chave, a 2,24 metros. **O RSSI diz com quem o verificador está conversando; ele não detecta o relay.**== Por isso a H3 não se sustenta neste layout. Pra um teste justo, a gente precisaria de relay e chave à mesma distância do carro.

**Onde apontar:** RTT à esquerda (esperado), RSSI à direita, insistindo na causa geométrica.

**Se sobrar tempo:** as falhas em broadcast (11 de 150 rodadas a 0,52 m) vieram de quadros perdidos, não da distância. Em unicast, nenhuma rodada expirou.

**Passa para o Johny:** =="Com os resultados na mão, o que eles significam? O Johny continua com a análise."==

**Se perguntarem:** *Então o RSSI é inútil?* Nesta bancada ele fica confundido pelo layout. Não dá pra concluir nada sobre detectores que combinam vários sinais.

---

# PERGUNTAS DIFÍCEIS (preparação)

1. **Se o relay soma ≈ 280 ms, como 2,6% das retransmitidas passam em 160 ms?**
   Nos dados (`data/analysis-20261118/cutoff.md`) o RTT mínimo das retransmitidas é 107,4 ms, igual ao das honestas, e numa campanha de replicação 8 de 50 rodadas ficaram abaixo do limite. É uma cauda rápida, concentrada em algumas campanhas, consistente com a fase da grade de conexão, **mas a causa não foi isolada**. Resposta honesta: "A gente reportou como encontrou. É justamente por isso que dizemos que nenhum limite único elimina os dois erros: ele estreita o ataque, mas não o elimina."
2. **Dez campanhas por condição é pouco?** É, ficou abaixo do piso de 30 que a gente planejou. Por isso só afirmamos efeitos grandes, com δ e IC por bootstrap, e deixamos a limitação declarada. A 2,24 m são 28 + 28.
3. ==**A distância não importa?** Até 2,24 m e com distâncias estimadas, não mudou o overhead. A falha por distância não foi alcançada.==
4. **Por que não testaram um smartphone?** Foi decisão de escopo: a chave é um emulador ESP32, e a pilha de um celular tem latência própria. Está nos próximos passos.
5. **Isso funciona em carro real?** Isso a gente não afirma. O resultado vale pra bancada e pro mecanismo.
6. ==**Por que BLE e não o PKES clássico?** O PKES é a motivação; reproduzi-lo exigiria rádio definido por software e bobina LF.==

---

# PONTOS A COMBINAR COM O JOHNY ANTES

- **Slide 11** diz "8–10 campanhas por condição", mas os dados atuais são 10 + 10 por distância e 28 + 28 a 2,24 m. Sugestão: "10 a 28". (A mesma frase está na nota do slide 5, na sua parte.)
- **Slide 4, nota:** o gancho diz "quatro placas de R$ poucos reais", frase de preenchimento. Troque por um valor real ou diga só "quatro placas baratas".
- **Slide 14:** a V2 já corrigiu a lista (hashes, 07/12, diretriz de IA). Conferir que a parte do cronograma diga 07/12 para o artigo e 09/12 para vídeo e slides.
- O Marco 4 ainda não teve feedback. Se o professor perguntar, o PDF de 22 páginas está em `Etapa 4\marco4-pkes.pdf`.
