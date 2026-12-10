# Cadastro em lote

1. Acrescente uma linha por produto em `items.jsonl`:
   `{"cat":"moto","sub":"pecas","marca":"...","ic":"chave","n":"Nome","tag":"Mais vendido","flash":1,"o":{"p":99.9,"de":"129","r":"4.8","v":"+1000 vendidos","ids":["123456-MLB123_122026"],"specs":[["Marca","..."]],"k":["destaque 1"],"link":"https://meli.la/..."}}`
2. Rode `node _ferramentas/ingest.js` na raiz do repositório. Ele ignora links que já existem e remove exemplos da mesma categoria/subcategoria.
3. Troque o `?v=` de `produtos.js` em `loja/index.html` e `loja/produto.html`, faça commit e push.
