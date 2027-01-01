# Volumes únicos em português

Estas edições partem dos PDFs em português. O texto corrido acompanha o tamanho da tela e da fonte. As ilustrações e os créditos das edições de origem foram preservados.

| Obra e arquivos editáveis | Edição em português | Livro |
|---|---|---|
| [Jardim de Avalon](jardim-de-avalon/OEBPS/text/) | Seven Nights | [EPUB](../../publicados/derivadas/jardim-de-avalon-pt-br.epub) |
| [Mahoutsukai no Yoru: Uma Aventura de Primeiro Amor](mahoutsukai-no-yoru-uma-aventura-de-primeiro-amor/OEBPS/text/) | Seven Nights | [EPUB](../../publicados/derivadas/mahoutsukai-no-yoru-uma-aventura-de-primeiro-amor-pt-br.epub) |
| [O Quarto da Bruxa Abril](o-quarto-da-bruxa-abril/OEBPS/text/) | Seven Nights | [EPUB](../../publicados/derivadas/o-quarto-da-bruxa-abril-pt-br.epub) |
| [Tsuki no Sango](tsuki-no-sango/OEBPS/text/) | Novel JP | [EPUB](../../publicados/derivadas/tsuki-no-sango-pt-br.epub) |

Em *O Quarto da Bruxa Abril*, a transcrição por OCR foi conferida página a página com a edição ilustrada. O livro oferece a história e o posfácio em texto, seguidos por uma galeria das páginas para leitura com a arte original.

## Como revisar e montar

1. Edite os capítulos em `OEBPS/text/`, preservando os identificadores, as ênfases e as pausas de cena. Para conferir a terminologia, use o glossário do Fate Café. Entre as formas adotadas estão “Artoria” e “Artefato Místico” em *Jardim de Avalon* e “grêmio estudantil” em *Mahoutsukai no Yoru*.
2. Se alterar a ordem das seções ou adicionar arquivos, atualize `content.opf`, `nav.xhtml` e `toc.ncx` em `OEBPS/`.
3. Na raiz do repositório, execute `python ferramentas/montar_derivadas.py` com Python 3.9 ou superior. O comando recria os quatro EPUBs em `publicados/derivadas/` a partir dos arquivos desta pasta, sem precisar dos PDFs.
4. Valide os EPUBs com EPUBCheck. Confira o sumário, as ilustrações, a busca e a posição de leitura no site antes de publicar uma revisão. O pacote de capítulos e os índices no R2 devem corresponder ao mesmo EPUB.

Esta conversão não contabiliza uma nova revisão humana integral das traduções.
