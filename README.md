# FinSight • Receita e rentabilidade

**Quem fatura mais também tem a maior margem bruta?** Uma análise de 16 empresas entre 2021 e 2025 com demonstrativos anuais da SEC.

[Baixar o painel interativo](https://github.com/carvalho-eng/finsight/raw/refs/heads/main/analise-vendas-sql/painel/FinSight.html) · [PDF de 2025](analise-vendas-sql/painel/docs/relatorio-2025.pdf) · [Consulta SQL](analise-vendas-sql/painel/consulta.sql) · [Método e fontes](analise-vendas-sql/painel/README.md)

![Visão geral do FinSight](analise-vendas-sql/painel/docs/capa.png)

## Três leituras de 2025

| Indicador | Líder entre as 16 empresas | Resultado |
| --- | --- | --- |
| Receita | Apple | US$ 416,16 bilhões |
| Margem bruta | Adobe | 89,27% |
| Crescimento anual da receita | NVIDIA | 114,20% |

Cada indicador aponta para uma empresa diferente. A receita mede escala, a margem mostra a parcela que sobra após custos diretos e a variação anual mede crescimento. Os exercícios encerram em meses distintos e os modelos de negócio variam.

## Explore em um minuto

1. Baixe **FinSight.html** no link acima e abra no navegador. Os dados e os ícones estão incorporados.
2. Em **Comparativo**, escolha NVIDIA e AMD. A diferença relativa usa a segunda empresa como referência. As taxas são comparadas em pontos percentuais.
3. Em **Análise histórica**, filtre por setor e exporte a série em CSV. Em **Relatórios**, salve a tabela em PDF pela janela de impressão.

## Da fonte ao painel

- **Python** valida período e identificador dos demonstrativos da SEC.
- **SQLite** calcula a variação anual com `LAG` por empresa. A consulta inclui 2020 como base antes de selecionar as 80 observações exibidas.
- **JavaScript e SVG** atualizam gráficos e tabelas no navegador. A margem do conjunto usa lucro bruto total dividido pela receita total.
- **Reprodução** — na [pasta do painel](analise-vendas-sql/painel), execute `bash baixar.sh` e depois `python3 gerar.py`. A versão publicada é um retrato dos dados, sem atualização automática.

Projeto de [Paulo Carvalho](https://github.com/carvalho-eng) · [LinkedIn](https://www.linkedin.com/in/paulo-carvalho-3a77a5300/)
