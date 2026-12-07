# Marco 5 — o que falta (estado em 2026-12-03)

Este arquivo existe para retomar o trabalho em outro computador. A memória do Claude Code não acompanha o repositório.

## Datas (atualizadas pelo professor)

| Data | Evento |
|---|---|
| 25/nov | Feedback do Marco 4 (ainda não chegou, até onde sei) |
| 30/nov | Revisão final para o Marco 5 (mini-seminário, já aconteceu) |
| **07/dez** | **Entrega do Marco 5: artigo final em PDF e materiais complementares, no SIGAA** |
| **09/dez** | **Vídeo (YouTube, não listado, 20 a 25 min) e slides em PPTX, no SIGAA** |
| 11/dez | Resultado final |

O artigo desenvolvido no Overleaf do professor não precisa de ZIP, mas o Overleaf deve estar atualizado até o prazo.

## O que há nesta pasta

- `Apresentacao_Seminário_V2.pptx`: slides do Johny (V2), com notas do apresentador. É a base do PPTX final.
- `Roteiro_Seminario_V2.md` e `.pdf`: roteiro do mini-seminário (partes do Ricardo e do Johny). Os trechos `==assim==` são as marcações do Ricardo (viram amarelo no PDF). Serve de base para o roteiro do vídeo.
- `artigo-base/marco4-pkes.tex` e `figures/`: o artigo do Marco 4 (22 páginas, 4 figuras em TikZ/PGFPlots), construído sobre o do Marco 3. É a base do artigo final. `marco4-pkes-Ricardo-Johny.pdf` é o PDF dessa versão.
- `artigo-base/template/`: `ieeeaccess.cls`, `IEEEtran.cls`, `Logo.png`, `notaglineLogo.png` e `bullet.png`, extraídos do template IEEE Access fornecido pelo professor (`Etapa 1/IEEE_Access_LaTeX_template.zip`). Os nomes dos logos têm maiúsculas porque a classe os pede assim.
  - **Para compilar:** copie `marco4-pkes.tex`, `figures/` e o conteúdo de `template/` para a mesma pasta e rode `pdflatex` duas vezes. Testado: 22 páginas, 0 erros. O mesmo vale para subir como projeto no Overleaf.

> **Atualização 05/12:** a lista de tarefas detalhada e o estado atual estão em `TASKS.md`. O artigo final está em `artigo-final/artigo-final-pt.tex`.

## Pendências, em ordem sugerida

1. **Artigo final (past tense, coerente).**
   - Partir de `artigo-base/marco4-pkes.tex`.
   - Tirar viabilidade e cronograma, enxugar a análise causal.
   - Manter PT e EN em sincronia (`paper/pt`, `paper/en` já têm os resultados).
   - Incluir a **diretriz de IA da UNIFEI** (pedida nos slides).
   - Johny revisa escopo e linguagem.
2. **Slides.** Atualizar o PPTX (data de entrega 07/12, 10 a 28 campanhas no slide 11, hashes). Entregar como link para PPTX no SIGAA.
3. **Vídeo.** 20 a 25 min no YouTube (não listado): histórico do caso, ataque, documentos comprobatórios (artigos, CVEs), hipóteses e casos não testados, análise do grupo. O roteiro do seminário cobre cerca de 14 min; falta expandir.
4. **Hashes SHA-256.** Regenerar e fixar no repositório (quebra de linha: CRLF no Windows gera diferença).
5. **Referências.** Conferidas e corrigidas em 03/12 (`REFERENCIAS-verificacao.md`). Resta os autores relerem os artigos citados para as afirmações sobre b2, b5 a b8, b10 e b22 a b26.
6. **Repositório.** Seção de 0,52 m com M-19 em `data/runs/README.md` (pode estar faltando). Atualizar README.
7. **Ainda em aberto.** O número de campanhas válidas (137) deve ser confirmado em `data/runs/INDEX.csv`. O Python 3.14 na tabela de ferramentas do artigo não foi verificado.

## Uso de IA (exigência da UNIFEI)

O artigo final precisa de uma seção "Uso de Inteligência Artificial Generativa" no início, com os prompts iniciais em apêndice ou nota de rodapé. Veja `IA-declaracao.md`: resumo do guia, como o trabalho do EC334E fez, texto proposto em PT e EN e as pendências.

## Decisões já tomadas

- Escopo: só a bancada de quatro CYDs. Sem alegações sobre carro real ou smartphone.
- Limitações declaradas: 10 campanhas por condição (28 a 2,24 m), PHY fixo em 1M, ordem alternada e não randomizada, chave sempre ao alcance direto do verificador.
- Estatística: a campanha é a unidade de inferência (Mann-Whitney, δ de Cliff, bootstrap por cluster, Holm, Wilson).
- Não há experimento obrigatório pendente. Campanhas extras (até 30 por célula) seriam opcionais, com cerca de 3,5 h de bancada por layout.
