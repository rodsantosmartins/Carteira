# Consolidação de carteira de FIIs

Uma página única que reúne, para cada fundo de uma carteira, o que normalmente
está espalhado em vários lugares: os últimos relatórios gerenciais, os indicadores
principais, as notícias e os comunicados oficiais.

A edição atual é a versão 1.33, de 29/12/2026, e cobre 18 fundos listados na B3.

**Página no ar:** https://rodsantosmartins.github.io/Carteira/

## O problema que o projeto resolve

Quem acompanha uma carteira de fundos imobiliários precisa, todo mês, abrir um PDF
de 15 a 40 páginas por fundo, cada um em um formato, e ainda buscar fatos relevantes
e notícias em outros sites. Com 18 fundos, são dezenas de documentos por trimestre.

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
| Logística e industrial | HGLG11, BTLG11, VILG11, FIIB11          |
| Papel (CRI)            | PCIP11, VRTA11, RECR11                  |
| Multiestratégia        | RBRX11                                  |
| Desenvolvimento        | TGAR11                                  |
| Agro (terras e Fiagro) | RZTR11, KNCA11, CRAA11                  |
| FI-Infra               | JURO11, IFRA11                          |

## O que a página mostra

**Abertura.** Uma rua de 18 prédios, um por fundo. O prédio inteiro é o valor
patrimonial da cota, e as janelas acesas mostram quanto disso o mercado paga (P/VP).

**Visão geral.** Tabela com cota de mercado, valor patrimonial por cota, P/VP,
rendimento, yield no mês, yield em 12 meses e um destaque por fundo (estável, atenção ou crítico).

**Seletores.** Botões para o tipo de fundo e um menu para escolher um ou vários fundos. A tabela e as fichas
passam a mostrar só a seleção, e um resumo calcula P/VP médio, yield médio no mês e em 12 meses,
maior desconto e maior yield do grupo.

**Desempenho.** Esta guia avalia o retorno dos fundos em 12 meses, 2, 3 e
5 anos ou no período máximo (até 10 anos), sempre com os rendimentos incluídos:

- carteira de partes iguais: R$ 100 divididos igualmente entre os fundos, sem rebalancear.
  No período máximo, cada fundo entra quando estreia;
- cada fundo contra uma referência à escolha: IFIX, Selic, IPCA, média do setor ou a
  carteira de partes iguais;
- Sharpe, risco e retorno, dividend yield e a parte do retorno que veio da cota e dos rendimentos;
- evolução de R$ 100 em cada fundo e a tabela com todos os números.

Os gráficos seguem os mesmos seletores.

**Renda.** Um seletor de período (12 meses, 2, 3 e 5 anos ou máximo) vale para a guia toda:
quanto cada fundo pagou por cota mês a mês, se o pagamento subiu ou caiu e uma simulação, com
um valor aplicado no início do período, de quanto teria entrado por mês, com ou sem
reinvestir os rendimentos. Também mostra se o
resultado cobre o que é distribuído, segundo os últimos relatórios.

**Riscos.** Seis riscos de cada fundo lado a lado (rendimento, vacância, crédito, dívida,
concentração e preço), com três níveis e a regra de cada um, e os pontos de atenção dos
relatórios reunidos por tema.

**Minha carteira.** Aceita todos os FIIs, Fiagros, FI-Infra e ações negociados na B3 nos últimos
12 meses, além dos 18 fundos com ficha. Quem visita digita o código e a quantidade e vê valor,
peso, P/VP, renda por mês (média dos últimos 12 meses, sem previsão), yield, um gráfico de 12 meses com
os proventos e a comparação com IFIX, IDIV, Selic e IPCA. As quantidades ficam só no navegador
(`localStorage`) e não são enviadas para nenhum servidor. Há um botão para apagar tudo e outro
para guardar uma cópia em arquivo. Esta parte lê os dados de `mercado.json`; sem ele, só os 18
fundos com ficha têm preço.

Com uma carteira preenchida, a guia se divide em quatro partes:

- *Painel:* o resumo do que interessa no dia a dia. Traz a rentabilidade contra IFIX, Ibovespa e CDI em
  até quatro períodos, o patrimônio mês a mês, a composição por tipo de ativo, os proventos do mês, os
  próximos pagamentos já anunciados, as maiores altas e baixas e os comunicados recentes enviados à CVM;
- *Ativos:* a lista, com o que a pessoa digitou, os pesos e os riscos;
- *No ano:* o desempenho feito com os extratos da B3, descrito abaixo;
- *12 meses:* as quantidades de hoje, como se estivessem na carteira há um ano, e a renda mês a mês.

No Painel, com os extratos, valem as compras e vendas do ano. Sem eles, valem as quantidades de hoje.

**O seu desempenho no ano**, na parte No ano de Minha carteira. Com os extratos de Negociação, Movimentação e Posição
da B3, a página refaz a carteira dia a dia desde o último pregão do ano anterior e mostra:

- *Patrimônio:* ganho em reais, rentabilidade pelo método de cotas, comparação com IFIX, IDIV, Selic e
  IPCA (também com os mesmos aportes, em reais), cada mês do ano, a maior queda e quanto a carteira do
  início teria rendido sem nenhuma compra nem venda;
- *Desde a compra:* quanto a pessoa pagou pelo que tem, pelo custo médio, quanto isso vale hoje, o
  resultado que já havia no início do ano e o que veio depois. O custo sai da Negociação dos anos
  anteriores, que a B3 oferece desde dezembro de 2019, com os desdobramentos, grupamentos, bonificações
  e trocas de código do período. Ele só vale quando a quantidade refeita bate com a posição do início do
  ano; onde não bate, a página pede o total pago. Nada disso muda o resultado do ano;
- *Proventos:* rendimentos, dividendos, juros sobre capital próprio, amortizações e bonificações, por
  mês, por tipo e por ativo, e o que ainda falta receber;
- *Cada ativo:* ganho, rentabilidade, proventos, quantidades, compras e vendas.

Um botão abre um exemplo com uma carteira inventada. Taxas e imposto sobre vendas não entram. O que está
emprestado conta na quantidade, e a taxa recebida aparece nos proventos. Na Movimentação, a saída e a
volta de um empréstimo se parecem com uma venda e uma compra: a página separa as que reconhece e, se
faltar a Negociação, avisa que o resultado é aproximado.

**Importar da B3.** Passo a passo, num quadro só, para baixar os extratos na Área do Investidor
da B3 e abrir aqui: posição de hoje, negociação do ano, posição do fim do ano anterior (ou o
relatório consolidado anual), movimentação do ano e, se a pessoa quiser, a negociação dos outros
anos. Os arquivos são lidos no próprio navegador, sem envio.

**Ficha de cada fundo**, sempre na mesma ordem:

1. Indicadores do relatório mais recente.
2. Retorno comparado em três períodos: contra o setor, IFIX, Selic e IPCA, com Sharpe.
3. Os três últimos relatórios lado a lado: cota, valor patrimonial, rendimento,
   resultado, um indicador próprio do segmento e o destaque do mês.
4. O relatório mais recente em detalhe.
5. Pontos de atenção.
6. Notícias e comunicados, com data e fonte.
7. Vídeos do YouTube sobre o fundo.
8. Link para o PDF oficial de cada relatório.

## De onde vêm os dados

- **Relatórios gerenciais:** documentos oficiais publicados na B3 (FNET e
  Fundos.NET). A página compara os três últimos de cada fundo.
- **Comunicados e fatos relevantes:** B3 e listagens do Clube FII.
- **Notícias:** veículos especializados, citados em cada item.
- **Cotações:** séries históricas da B3, fechamento diário de 23/12/2016 a 23/12/2026.
- **Rendimentos:** B3 nos últimos 12 meses e, antes disso, Investidor10. Em HGLG11, BTLG11,
  RBRX11 e PCIP11, todos vieram do Investidor10. As datas foram conferidas com as marcas de
  ex-rendimento da B3. Dois pagamentos antigos do IFRA11
  vieram do relatório do gestor.
- **Proventos e desdobramentos dos demais ativos de Minha carteira:** consolidação de fontes
  públicas (Investidor10, Dados B3, Rendia e outras), 12 meses, conferida com as marcas da B3.
- **Valor patrimonial da cota em Minha carteira:** nos 18 fundos com ficha, o do relatório; nos
  demais, os dados abertos da CVM (informe mensal dos FIIs e dos Fiagros, informe diário dos
  FI-Infra).
- **Desdobramentos, grupamentos, bonificações e trocas de código desde dezembro de 2019:** a mesma
  consolidação de fontes públicas, com cada fator confirmado pela mudança do preço na B3 (`antigos.py`).
- **IFIX e IDIV:** fechamento diário da B3.
- **Última cotação em Minha carteira:** uma planilha do Google com a função `GOOGLEFINANCE`,
  publicada em CSV, com atraso de até 20 minutos. A página baixa a lista inteira, sem dizer quais
  ativos a pessoa tem. Quando falta a cotação ou a planilha não responde, vale o fechamento de
  `mercado.json`. O retorno e os gráficos usam sempre os fechamentos da B3.
- **Selic, IPCA e CDI:** Banco Central, séries 11, 433 e 12.
- **Ibovespa no Painel:** o fechamento na B3 do BOVA11, fundo que segue o índice.
- **Comunicados no Painel:** dados abertos da CVM, com fatos relevantes, comunicados, avisos, assembleias,
  relatórios e resultados dos 30 dias anteriores à atualização da base (`avisos.json`).

Levantamento dos relatórios atualizado em 25/12/2026. Dezesseis fundos já tinham o relatório de novembro;
TGAR11 e FIIB11 estavam no de outubro. O rodapé da página mostra a versão, o horário
da atualização e a data das cotações.

## Como os números foram tratados

- Cota, valor patrimonial e rendimento são os do próprio relatório, na data de
  referência dele.
- Yield no mês é o rendimento dividido pela cota de mercado da referência.
- Quando o relatório não informa um número, a ficha mostra "n/d" ou explica como
  ele foi calculado. Valores calculados aparecem com "≈".
- As médias do resumo são simples, sem ponderar pelo tamanho dos fundos.
- Retorno total é a variação da cota mais os rendimentos, reinvestidos no fechamento da
  data ex. Volatilidade é o desvio-padrão dos retornos diários, anualizado.
- Sharpe é o retorno ao ano menos a Selic ao ano, dividido pela volatilidade ao ano.
- Nos períodos maiores que 12 meses, as comparações usam o retorno ao ano. Um fundo só
  entra em um período se tiver histórico completo nele.
- O período máximo começa em 23/12/2016. A carteira de partes iguais e a média do setor
  começam com os fundos já negociados; cada fundo novo entra no dia da estreia na B3, e só
  nesse dia a divisão em partes iguais é refeita.
- A média do setor é a dos fundos do mesmo tipo nesta página, e não a do mercado inteiro.
- A Selic está bruta, antes do imposto de renda. O IPCA usa os últimos meses publicados.
  O IFIX não inclui Fiagros nem FI-Infra.
- Dividend yield de 12 meses é a soma dos rendimentos dividida pela cota atual.
- Na guia Renda, o mês é aquele em que a cota passa a ser negociada sem o rendimento. Cobertura é o resultado dividido pelo
  rendimento, em até três relatórios, e pode incluir ganhos que não se repetem.
- Os níveis de risco usam limites definidos neste projeto, descritos na própria guia. Servem
  para comparar os fundos entre si.
- As cotas foram ajustadas pelos desdobramentos do HGBS11 (2018 e 2025), do HGLG11 (2018) e do
  RBRX11 (2023). BTLG11 e PCIP11 incluem o período com os códigos antigos, TRXL11 e CVBI11.
  Direitos de subscrição não entram na conta.
- No desempenho do ano, a rentabilidade de cada dia é (valor no fim do dia + vendas + proventos) dividido por
  (valor na véspera + compras), e os dias se acumulam. O provento conta no dia em que a cota passa a ser
  negociada sem ele; na parte Proventos, com o extrato, conta no dia em que caiu na conta.
- Em Minha carteira, os juros sobre capital próprio entram sem o imposto retido na fonte
  (15% até 2025 e 17,5% desde 2026). Amortização conta no retorno, mas não na renda.

## Limitações

- É um retrato de uma data. Os dados não se atualizam sozinhos.
- Os meses de referência não são os mesmos para todos os fundos, o que afeta as
  comparações e as médias.
- Os destaques de cada mês vêm de leitura automática dos relatórios. Os
  números-chave foram conferidos no texto dos PDFs, mas vale checar no documento
  original antes de usar um dado para decidir.
- Os vídeos listados são, na maioria, anteriores aos relatórios mais recentes.
- O Sharpe de 12 meses muda muito com um único mês ruim. Os períodos maiores são mais
  confiáveis, e retorno passado não garante retorno futuro.

## Contagem de visitas

A página usa o GoatCounter para contar visitas. Ele não usa cookies e não guarda o
endereço IP de quem visita. O total aparece no rodapé e pode demorar até quatro horas para
atualizar. Se o contador estiver desligado ou bloqueado, o rodapé mostra só o aviso.

## Como o projeto está organizado

| Arquivo        | Para que serve                                                              |
|----------------|-----------------------------------------------------------------------------|
| `index.html`   | A página pronta. Abre em qualquer navegador.                                |
| `mercado.json` | Base de 12 meses dos ativos da B3, lida pela guia Minha carteira.           |
| `avisos.json`  | Comunicados recentes dos ativos, lidos pelo Painel.                         |
| `README.md`    | Este texto.                                                                 |
| `LICENSE`      | Licença MIT.                                                                |

A página é gerada por scripts em Python que não estão neste repositório. Para publicar
uma versão nova, basta substituir o `index.html`, o `mercado.json` e o `avisos.json` na branch `main`: o GitHub
Pages atualiza o site em alguns minutos. A rotina em `.github/workflows` está desligada.

## Aviso

Este material é um resumo informativo e não é recomendação de investimento.

## Licença

O código e a página estão sob a licença MIT (arquivo `LICENSE`). A licença não
cobre o material de terceiros para o qual a página aponta: relatórios, comunicados,
reportagens e vídeos continuam pertencendo a quem os publicou.
