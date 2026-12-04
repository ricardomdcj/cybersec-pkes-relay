# Uso de IA generativa no artigo final (Guia de Referência da UNIFEI)

Fonte: `Guia de referência: uso de ferramentas de IAG em trabalhos acadêmicos e na pesquisa` (UNIFEI, 18 páginas).
Cópia local no EC334E: `Mestrado\EC334E\Artigo_Final\referencias\GuiadereferênciaIAUnifei.pdf`.
O trabalho do EC334E (energia solar) já aplicou o guia. Este arquivo adapta o que serve ao PKES. O template do artigo é outro, então só o conteúdo foi aproveitado.

## O que o guia exige (resumo)

1. **Seção no início do trabalho**, intitulada "Uso de Inteligência Artificial Generativa", com a ferramenta, a finalidade, a extensão e o tipo de contribuição. O guia dá um texto sugerido, que termina com a frase de que o autor revisou tudo e "assume integral responsabilidade pela precisão, originalidade, integridade dos dados, interpretações e conclusões".
2. **Uso significativo na metodologia ou na análise** (o nosso caso): detalhar também no corpo do texto (Metodologia e/ou Resultados) e apresentar os **prompts, ao menos os iniciais, em nota de rodapé ou apêndice**.
3. A IA **não pode ser autora ou coautora**, o texto não pode ser integralmente gerado por IA, e a contribuição intelectual tem de ser dos autores.
4. **Não gerar nem alterar dados** nem simular resultados experimentais sem explicitar o uso.
5. A IA pode inventar autores, dados e referências: **tudo precisa ser conferido em fonte primária**.
6. Não inserir dados sensíveis, pessoais ou sigilosos na ferramenta.
7. Checklist final: uso declarado e descrito, informações e referências conferidas, nenhum dado sensível inserido, conformidade com as normas da instituição e do evento.

## Como o EC334E fez

- Bloco "Uso de Inteligência Artificial Generativa" no **início** do artigo, em fonte pequena, logo após o resumo, e uma menção na Metodologia ("com apoio da ferramenta de IA declarada no início do artigo").
- Texto adaptado do modelo do guia: "…utilizaram a ferramenta de inteligência artificial Claude (Anthropic) na coleta e organização dos dados públicos, na implementação em Python dos modelos…, e na redação e revisão do texto. Após o uso da ferramenta, todo o conteúdo foi revisado e validado pelos autores…".
- **Ficou pendente lá:** os prompts em nota de rodapé ou apêndice, e a revisão do texto pelo autor. Aqui vale fazer completo.

## O que muda para o PKES

O uso de IA aqui foi mais amplo, e isso tem de aparecer:

- **Firmware e ferramentas:** escrita e revisão do firmware (C, ESP-IDF) e dos scripts de captura e análise (Python).
- **Análise e figuras:** estatística, tabelas e figuras geradas a partir dos registros brutos.
- **Texto:** redação e revisão dos artigos em português e inglês, tradução, preparação de slides e roteiros.
- **Dados:** as medições foram feitas **pelos autores na bancada**. A IA não gerou nem alterou dados experimentais. Esse ponto responde diretamente ao item 4 do guia, e é verdadeiro e verificável: o repositório tem logs brutos com hashes SHA-256 e o script de estatística reproduz o arquivo publicado.
- **Rastreabilidade pública:** o repositório é público e **55 dos 66 commits** têm a linha `Co-Authored-By: Claude …` (modelos Haiku 5.5, Sonnet 5.5, Opus 4.8 e Opus 5.5). Isso é transparência sobre o processo. Não faz da ferramenta coautora do artigo, e o artigo não a lista como autora. Vale uma frase na declaração.

## Texto proposto (rascunho para o Ricardo e o Johny conferirem)

**PT**

> **Uso de Inteligência Artificial Generativa.** Na preparação deste trabalho, os autores declaram que foi utilizada a ferramenta de inteligência artificial Claude (Anthropic), por meio do Claude Code, para: (i) escrever e revisar o firmware das placas (C, ESP-IDF) e os scripts de captura e análise (Python); (ii) calcular as estatísticas e gerar as tabelas e figuras a partir dos registros brutos; (iii) redigir, revisar e traduzir o texto, em português e em inglês, e preparar slides e roteiros; e (iv) apoiar a organização da revisão bibliográfica. As medições foram realizadas pelos autores na bancada física, e a ferramenta não gerou nem alterou dados experimentais; os números do artigo são reproduzíveis a partir dos registros brutos pelos scripts do repositório, com somas SHA-256. As referências foram conferidas pelos autores em fontes primárias. Após o uso da ferramenta, todo o conteúdo foi revisado e validado pelos autores, que assumem integral responsabilidade pela precisão, originalidade, integridade dos dados, interpretações e conclusões apresentadas no documento intitulado "[título]" (artigo final da disciplina EC343E). A ferramenta não é autora nem coautora do trabalho. O histórico de commits do repositório público registra a assistência da ferramenta.

**EN**

> **Use of Generative Artificial Intelligence.** In preparing this work, the authors used the generative AI tool Claude (Anthropic), through Claude Code, to: (i) write and review the board firmware (C, ESP-IDF) and the capture and analysis scripts (Python); (ii) compute the statistics and generate tables and figures from the raw logs; (iii) draft, revise and translate the text, in Portuguese and English, and prepare slides and scripts; and (iv) help organise the literature review. The measurements were taken by the authors on the physical bench, and the tool neither generated nor altered experimental data; the paper's numbers can be reproduced from the raw logs with the repository scripts, with SHA-256 checksums. The authors checked the references against primary sources. After using the tool, the authors reviewed and validated all content and take full responsibility for the accuracy, originality, data integrity, interpretations and conclusions in the document "[title]" (final paper, course EC343E). The tool is not an author or co-author. The public repository's commit history records the tool's assistance.

Onde pôr: logo depois do resumo, em bloco curto, como no EC334E. Mais **uma frase na Metodologia** apontando para ele e para o apêndice. Mais **um apêndice** "Prompts iniciais".

## Pendências para fechar essa parte

1. **Conferir o texto** com o Ricardo (e com o Johny, se ele também usou IA nos slides ou nas notas do apresentador). Eu não sei se ele usou, então a declaração só vale para quem o Ricardo confirmar.
2. **Prompts iniciais** em apêndice ou nota de rodapé (o guia pede ao menos os iniciais). Os registros das sessões do Claude Code existem na máquina do Ricardo e podem ser consultados para escolher os pedidos iniciais mais representativos: firmware, análise estatística, redação do artigo. Decidir quantos e quais.
3. **Conferir as referências em fonte primária.** É a pendência mais séria, porque é exatamente o que o guia alerta. Ainda sem verificação: IEEE 802.15.4z, texto do CCC Digital Key 3.0, entradas de Suresh et al., e os DOIs.
4. Conferir que nenhum dado sensível foi colocado na ferramenta. A chave pré-compartilhada da bancada não tem valor externo e está no repositório público; os dados de contato do Ricardo não aparecem nos artigos.
5. Declarar também nos **slides** e no **vídeo** (uma linha no slide final e uma frase na fala).
6. Citar o Turnitin? O guia menciona a ferramenta da UNIFEI para verificar originalidade. Vale o professor confirmar se pede.
