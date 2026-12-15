# Consolidação de carteira de FIIs

Uma página única que reúne, para cada fundo de uma carteira, o que normalmente
está espalhado em vários lugares: os últimos relatórios gerenciais, os indicadores
principais, as notícias e os comunicados oficiais.

A edição atual é de dezembro de 2026 e cobre 14 fundos listados na B3.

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
| Terras agrícolas       | RZTR11                                  |
| Fiagro                 | KNCA11, CRAA11                          |
| FI-Infra               | JURO11, IFRA11                          |

## O que a página mostra

**Visão geral.** Tabela com cota de mercado, valor patrimonial por cota, P/VP,
rendimento, yield no mês e um destaque por fundo (estável, atenção ou crítico).

**Seletores.** Escolha um tipo de fundo, um ou vários fundos. A tabela e as fichas
passam a mostrar só a seleção, e um resumo calcula P/VP médio, yield médio, maior
desconto e maior yield do grupo.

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
  Fundos.NET). Foram lidos 42 relatórios, três por fundo.
- **Comunicados e fatos relevantes:** B3 e listagens do Clube FII.
- **Notícias:** veículos especializados, citados em cada item.
- **Cota recente:** Clube FII, consultado entre 11 e 14/12/2026.

Levantamento feito em 14/12/2026. Oito fundos já tinham o relatório de novembro;
os outros seis estavam no de outubro.

## Como os números foram tratados

- Cota, valor patrimonial e rendimento são os do próprio relatório, na data de
  referência dele.
- Yield no mês é o rendimento dividido pela cota de mercado da referência.
- Quando o relatório não informa um número, a ficha mostra "n/d" ou explica como
  ele foi calculado. Valores calculados aparecem com "≈".
- As médias do resumo são simples, sem ponderar pelo tamanho dos fundos.

## Limitações

- É um retrato de uma data. Os dados não se atualizam sozinhos.
- Os meses de referência não são os mesmos para todos os fundos, o que afeta as
  comparações e as médias.
- Os destaques de cada mês vêm de leitura automática dos relatórios. Os
  números-chave foram conferidos no texto dos PDFs, mas vale checar no documento
  original antes de usar um dado para decidir.
- Os vídeos listados são, na maioria, anteriores aos relatórios mais recentes.

## Como o projeto está organizado

| Arquivo                      | Para que serve                                             |
|------------------------------|------------------------------------------------------------|
| `index.html`                 | A página pronta. É um arquivo só e abre em qualquer navegador. |
| `build.py`                   | Gera o `index.html`. Guarda todos os dados e o visual.      |
| `COMO-PUBLICAR-NO-GITHUB.md` | Passo a passo para subir o projeto e ativar o GitHub Pages. |
| `LICENSE`                    | Licença MIT.                                                |

## Como atualizar para um novo mês

1. Baixe os novos relatórios na B3.
2. Em `build.py`, atualize as três listas de dados:
   - `FUNDS`: indicadores, resumo, pontos de atenção e notícias de cada fundo;
   - `HIST`: a linha de cada um dos três últimos relatórios;
   - `VID`: os vídeos.
3. Rode `python3 build.py`. Só precisa de Python 3, sem pacotes extras.
4. Envie o novo `index.html` para o repositório.

Para incluir ou tirar um fundo, acrescente ou remova a entrada dele nas três listas.
As cores ficam no bloco `:root` do CSS, dentro do mesmo arquivo.

## Aviso

Este material é um resumo informativo e não é recomendação de investimento.

## Licença

O código e a página estão sob a licença MIT (arquivo `LICENSE`). A licença não
cobre o material de terceiros para o qual a página aponta: relatórios, comunicados,
reportagens e vídeos continuam pertencendo a quem os publicou.
