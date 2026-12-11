WITH serie AS (
 SELECT *, LAG(receita) OVER (PARTITION BY empresa ORDER BY ano) AS anterior
 FROM vendas
)
SELECT empresa, ano, fim, receita, lucro,
       100.0 * lucro / NULLIF(receita,0) AS margem,
       100.0 * (receita-anterior) / NULLIF(anterior,0) AS crescimento
FROM serie WHERE ano >= 2021 ORDER BY ano, receita DESC;
