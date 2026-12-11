# FinSight | Análise de receita e rentabilidade
Paulo Carvalho · SQL, SQLite, Python e JavaScript

## Pergunta de negócio
As empresas que mais faturam também apresentam as maiores margens brutas? A seleção reúne 16 empresas com demonstrações anuais em dólares. Não representa o mercado inteiro.

## Como executar
Abra site/index.html com a pasta site/marcas ao lado do arquivo. Para servir localmente, use python3 -m http.server 8765 --directory site.
Para reconstruir o painel a partir dos dados públicos, execute bash baixar.sh e depois python3 gerar.py nesta pasta. Requer curl, Bash e Python 3.10 ou superior. Os JSON brutos ficam fora do Git.

## Fluxo de dados
1. empresas.json associa cada nome ao CIK da SEC. baixar.sh baixa Companyfacts em USD. O rodapé contém os links individuais.
2. gerar.py lê demonstrações 10-K de exercício completo, com duração de 356 a 374 dias e entrega de 1 a 149 dias após o encerramento. Usa o exercício fiscal indicado no documento, com o ano de encerramento em janeiro para Salesforce. Não combina revisões posteriores de anos anteriores. Compara período, início e accession number antes de unir receita e lucro.
3. O banco SQLite em memória usa empresa e ano como chave primária. consulta.sql usa LAG por empresa, ordenado por exercício, antes de retirar 2020. Assim o crescimento de 2021 tem base. O gerador exige 80 linhas com crescimento calculável e lucro positivo inferior à receita. Essa validação é específica desta amostra.
4. O HTML contém os resultados calculados. Os filtros e rankings operam no navegador. O painel é um retrato dos dados, sem atualização automática.

## Definições
- Receita anual em USD. Entre os campos disponíveis prevalece RevenueFromContractWithCustomerExcludingAssessedTax, seguido de Revenues e SalesRevenueNet.
- Lucro bruto é GrossProfit ou, para Alphabet, Meta, Netflix e Qualcomm, receita menos CostOfRevenue. Não é lucro líquido.
- Margem bruta = 100 × soma dos lucros brutos / soma das receitas. A média simples das margens daria peso igual a empresas de tamanhos diferentes.
- Crescimento anual = 100 × (receita atual / receita anterior − 1). Na visão conjunta, cada receita anterior é recuperada pela taxa individual antes da soma.
- Comparativo em valores monetários mostra A − B e 100 × (A / B − 1). Taxas usam pontos percentuais. O comparativo tem seletores próprios independentes do setor.
- CSV em dólares e taxas percentuais, separado por ponto e vírgula. Histórico exporta todos os anos visíveis. PDF usa a caixa de impressão do navegador.
- Os gráficos coletivos mostram as três líderes em receita do ano final. O ranking de margem exibe até cinco. A tabela inclui todas as linhas filtradas.

## Exemplo para entrevista
Em 2025 a Apple liderou em receita, com US$ 416,16 bilhões. A Adobe teve a maior margem bruta, 89,27%. Faturamento mede escala e margem mede quanto sobra após os custos diretos. Os modelos de negócio e datas fiscais são diferentes. Para investigar melhor, filtre Semicondutores e compare NVIDIA e AMD. As duas encerram o exercício em meses diferentes, portanto a comparação não equivale a um mesmo ano civil.

## Limitações e créditos
Dados públicos SEC Companyfacts, formulários 10-K. Setores agrupados para exploração, sem classificação oficial. Ícones dos domínios corporativos obtidos via Google Favicons e marcas pertencentes aos respectivos titulares. Sem vínculo ou endosso das empresas.
