# Diário da MotoGP

Site do canal [@diariodamotogp](https://www.youtube.com/@diariodamotogp): portal de notícias e Loja do Diário.

- `build.py` gera as páginas do portal (notícias, calendário, classificação, páginas institucionais). Para publicar uma notícia, acrescente um item em `NOTICIAS` e rode `python3 build.py`.
- `loja/produtos.js` guarda os produtos da loja e os links de afiliado.
- `loja/index.html` é a vitrine; `loja/produto.html?id=N` é a página de cada produto.
- `assets/` tem o logo, o favicon e o CSS do portal.
- Sempre que `loja/produtos.js` mudar, atualize o número `?v=` nas linhas `<script src="produtos.js?v=...">` de `loja/index.html` e `loja/produto.html`, para os navegadores baixarem a versão nova.
