# Verificação das referências (2026-12-03)

As 29 referências do artigo (`b1` a `b30`; não existe `b11`) foram conferidas em fonte primária: registro do DOI no Crossref, página oficial do evento ou da editora, o PDF do artigo ou a página do próprio órgão. Também foram conferidas as afirmações numéricas que o texto atribui a elas.

## Correções feitas

| Ref. | Problema | Correção |
|---|---|---|
| b1 Francillon et al. | A URL do NDSS dava 404 (faltavam "on" e "in" no endereço) | URL corrigida para `.../relay-attacks-on-passive-keyless-entry-and-start-systems-in-modern-cars/` |
| b9 CCC Digital Key 3.0 | Título incompleto e sem endereço | "Digital Key Release 3.0 white paper: The future of vehicle access", jan. 2022, com URL da página de white papers do CCC |
| b28 Hancke e Kuhn | Nome da conferência abreviado e inexato ("IEEE/Create-Net SecureComm") | Nome oficial: 1st Int. Conf. on Security and Privacy for Emerging Areas in Communications Networks (SecureComm) |
| b29 ESP32 datasheet v5.3 | Citava as Tabelas 5-6 a 5-8. Na v5.3 a 5-6 é Wi-Fi, mas a 5-7 e a 5-8 são Bluetooth **BR**, não LE | Tabelas **5-6** (Wi-Fi), **5-11** e **5-12** (receptor e transmissor Bluetooth LE) |
| b30 IEEE 802.15.4z | Título não era o oficial | "IEEE Standard for Low-Rate Wireless Networks—Amendment 1: Enhanced Ultra Wideband (UWB) Physical Layers (PHYs) and Associated Ranging Techniques" |

As correções estão em `marco5/artigo-base/marco4-pkes.tex`, `paper/pt/paper-pt.tex` e `paper/en/paper-en.tex`. Os três recompilam sem erros e sem referências indefinidas, e os PDFs de `paper/` foram regenerados.

## Resultado por referência

**Conferidas e corretas (autores, título, evento, ano, páginas):**
b2 Bianchi et al. (USENIX VehicleSec 2025, pp. 161–178, com Pavan como quarto autor), b3 Staat et al. (WiSec 2022, pp. 60–72), b4 Khan (NCC Group, 15 mai. 2022), b5 Singh, Leu e Čapkun (NDSS 2019), b6 Singh et al. (WiSec 2021, pp. 227–237), b7 Leu et al. (USENIX Security 2022, pp. 1343–1359), b8 Anliker et al. (USENIX Security 2023, pp. 19–36), b10 Suresh et al. (ETASR, v. 15, n. 5, pp. 26965–26970, 2025), b12 Runeson e Höst (v. 14, n. 2, pp. 131–164, 2009; o Crossref registra 2008 pela publicação online), b13 Koscher et al. (IEEE S&P 2010, pp. 447–462), b15 Demartini (Canaltech, 8 abr. 2022), b16 Drimer e Murdoch (USENIX Security 2007, pp. 87–102), b17 Clark (The Register, 6 abr. 2023, título "CAN do attitude…"), b18 Eurojust (14 out. 2022), b19 AUTOHAUS (20.08.2026), b20 Bluetooth SIG (v1.1, 15 jan. 2025), b21 CAPEC-94 (título confere), b22 Wang et al. (COMPSAC 2019), b23 Revadigar et al. (COMSNETS 2020), b24 Abidin et al. (TCHES 2021, n. 2, pp. 106–135), b25 Xie et al. (NDSS 2023), b26 Suresh et al. (IEEE Access, v. 13, pp. 67531–67547, 2025), b27 Brands e Chaum (EUROCRYPT'93, LNCS 765, pp. 344–359), b14 ISO/SAE 21434:2021 (edição e título confirmados na ISO).

**Afirmações numéricas conferidas no texto-fonte:**
- Francillon et al.: 10 modelos de 8 fabricantes, ataque testado a até 50 m (sem linha de visada) → confere com "50 m".
- Staat et al.: Tesla Model 3 (2019) destravado com o celular a 69 m e ligado a 67 m; atraso de hardware do relay de cerca de 30 ns; alcance de mais de 90 m na manipulação do MCPR → confere com "67–69 m" e "30 ns".
- Khan (NCC): relay segue eficaz com até 80 ms de latência artificial somada, e o relay de camada de enlace acrescenta cerca de 8 ms → confere com "80 ms" e "+8 ms".

## Ressalvas que restam (baixo risco)

- **b27 (Brands e Chaum):** o evento é de 1993, mas os anais (LNCS 765) saíram em 1994. O artigo usa 1993, que é a forma mais comum. Aceitável.
- **b22 e b23:** páginas acrescentadas em 05/12 (b22: 817–822; b23: 282–289), conferidas no Crossref.
- **b9 (CCC):** o white paper é público no site do CCC, mas a página de download pede cadastro gratuito. A URL citada é a página de white papers.
- **b14 (ISO/SAE 21434):** norma paga, conferida só pela página da ISO (edição, ano e título), não pelo texto.
- **b19 (AUTOHAUS):** fonte secundária sobre o teste do ADAC; o artigo já a marca assim.
- **Não conferi o texto integral** de b2, b5–b8, b10, b22–b26 além dos metadados oficiais. As afirmações do artigo sobre esses trabalhos devem ser relidas pelos autores contra os artigos, como o guia da UNIFEI pede.
