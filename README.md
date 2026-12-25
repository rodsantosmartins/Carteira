# Consolidação de carteira de FIIs

Uma página única que reúne, para cada fundo de uma carteira, o que normalmente
está espalhado em vários lugares: os últimos relatórios gerenciais, os indicadores
principais, as notícias e os comunicados oficiais.

A edição atual é a versão 1.12, de 24/12/2026, e cobre 14 fundos listados na B3.

**Página no ar:** https://rodsantosmartins.github.io/Carteira/

## O problema que o projeto resolve

Quem acompanha uma carteira de fundos imobiliários precisa, todo mês, abrir um PDF
de 15 a 40 páginas por fundo, cada um em um formato, e ainda buscar fatos relevantes
e notícias em outros sites. Com 14 fundos, são dezenas de documentos por trimestre.

Este projeto consolida essa leitura em um só lugar, com o mesmo formato para todos
os fundos, de modo que dê para:

- comparar os fundos entre si em uma tabela;
- ver a evolução de cada fundo nos três últimos relatórios, mês a mês;
- identificar rápido o que mudou e o que merece atenção;
- chegar ao documento original com um clique, para conferir.

## Fundos cobertos

| Tipo                   | Fundos                                  |
|------------------------|-----------------------------------------|
| Shoppings              | XPML11, HGBS11, VISC11, PMLL11          |
| Logística e industrial | VILG11, FIIB11                          |
| Papel (CRI)            | VRTA11, RECR11                          |
| Desenvolvimento        | TGAR11                                  |
| Agro (terras e Fiagro) | RZTR11, KNCA11, CRAA11                  |
| FI-Infra               | JURO11, IFRA11                          |

## O que a página mostra

**Abertura.** Uma rua de 14 prédios, um por fundo. O prédio inteiro é o valor
patrimonial da cota, e as janelas acesas mostram quanto disso o mercado paga (P/VP).

**Visão geral.** Tabela com cota de mercado, valor patrimonial por cota, P/VP,
rendimento, yield no mês, yield em 12 meses e um destaque por fundo (estável, atenção ou crítico).

**Seletores.** Botões para o tipo de fundo e um menu para escolher um ou vários fundos. A tabela e as fichas
passam a mostrar só a seleção, e um resumo calcula P/VP médio, yield médio no mês e em 12 meses,
maior desconto e maior yield do grupo.

**Gráficos de desempenho.** Uma segunda aba compara os fundos em 12 meses: risco e
retorno (volatilidade contra retorno total), retorno total, dividend yield e a
evolução de R$ 100 aplicados em cada fundo, um quadro por fundo. Os gráficos seguem os mesmos seletores.

**Ficha de cada fundo**, sempre na mesma ordem:

1. Indicadores do relatório mais recente.
2. Os três últimos relatórios lado a lado: cota, valor patrimonial, rendimento,
   resultado, um indicador próprio do segmento e o destaque do mês.
3. O relatório mais recente em detalhe.
4. Pontos de atenção.
5. Notícias e comunicados, com data e fonte.
6. Vídeos do YouTube sobre o fundo.
7. Link para o PDF oficial de cada relatório.

## De onde vêm os dados

- **Relatórios gerenciais:** documentos oficiais publicados na B3 (FNET e
  Fundos.NET). A página compara os três últimos de cada fundo.
- **Comunicados e fatos relevantes:** B3 e listagens do Clube FII.
- **Notícias:** veículos especializados, citados em cada item.
- **Cota recente:** fechamento de 23/12/2026 no Yahoo Finance.
- **Cotações e rendimentos de 12 meses (gráficos):** Yahoo Finance, de 23/12/2025 a
  23/12/2026.

Levantamento atualizado em 24/12/2026. Doze fundos já tinham o relatório de novembro;
TGAR11 e FIIB11 estavam no de outubro. O rodapé da página mostra a versão, o horário
da atualização e a data das cotações.

## Como os números foram tratados

- Cota, valor patrimonial e rendimento são os do próprio relatório, na data de
  referência dele.
- Yield no mês é o rendimento dividido pela cota de mercado da referência.
- Quando o relatório não informa um número, a ficha mostra "n/d" ou explica como
  ele foi calculado. Valores calculados aparecem com "≈".
- As médias do resumo são simples, sem ponderar pelo tamanho dos fundos.
- Nos gráficos, retorno total é a variação da cota mais os rendimentos reinvestidos
  na data ex. Volatilidade é o desvio-padrão dos retornos diários, anualizado.
  Dividend yield de 12 meses é a soma dos rendimentos dividida pela cota atual.
- Cotações com erro evidente de unidade na fonte são descartadas (ocorreu em três
  dias do XPML11).

## Limitações

- É um retrato de uma data. Os dados não se atualizam sozinhos.
- Os meses de referência não são os mesmos para todos os fundos, o que afeta as
  comparações e as médias.
- Os destaques de cada mês vêm de leitura automática dos relatórios. Os
  números-chave foram conferidos no texto dos PDFs, mas vale checar no documento
  original antes de usar um dado para decidir.
- Os vídeos listados são, na maioria, anteriores aos relatórios mais recentes.

## Como o projeto está organizado

| Arquivo      | Para que serve                                                 |
|--------------|----------------------------------------------------------------|
| `index.html` | A página pronta. É um arquivo só e abre em qualquer navegador. |
| `README.md`  | Este texto.                                                    |
| `LICENSE`    | Licença MIT.                                                   |

A página é gerada por scripts em Python que não estão neste repositório. Para publicar
uma versão nova, basta substituir o `index.html` na branch `main`: o GitHub Pages
atualiza o site em alguns minutos.

## Aviso

Este material é um resumo informativo e não é recomendação de investimento.

## Licença

O código e a página estão sob a licença MIT (arquivo `LICENSE`). A licença não
cobre o material de terceiros para o qual a página aponta: relatórios, comunicados,
reportagens e vídeos continuam pertencendo a quem os publicou.
