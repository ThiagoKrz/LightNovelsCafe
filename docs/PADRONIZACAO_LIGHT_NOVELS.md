# Padronização das light novels

A revisão parte do [PR #2 de PH1355](https://github.com/ThiagoKrz/LightNovelsCafe/pull/2) (`dede51d`) e da [revisão dos nove volumes de Fate/strange Fake](REVISAO_STRANGE_FAKE.md) (`b9c4cbc`). O capítulo 35 de *Case Files* 1 também recebeu uma correção no PR.

| Obra | Volumes conferidos | EPUBs atualizados nesta rodada |
| --- | --- | --- |
| Fate/Apocrypha | 1 a 5 | 1 a 5 |
| Lord El-Melloi II Case Files | 1 a 4 | 1 a 4 |
| The Clock Tower of 2015 | 1 | 1 |
| Fate/strange Fake | 1 a 9 | 7 e 9 |

O volume 5 de *Case Files* está em preparação. Os quatro EPUBs de `publicados/derivadas/` passaram por uma busca das variantes do título de mestre de marionetes. Nenhum precisou de alteração.

## Decisões de tradução

- **Mestra de marionetes** para Aozaki Touko e **mestre de marionetes** para Rohngall e Faldeus. Em *Case Files*, conferir os arquivos 030 do volume 2 e 033 do volume 3. Os brinquedos e o corpo de argila de Enkidu têm sentidos próprios.
- **Oficina de mago** para 魔術工房 e **oficina** para 工房. O uso de laboratório depende da atividade descrita.
- **Associação dos Magos**, **Igreja Sagrada**, **Selo de Comando**, **Artefato Místico**, **Ocultação de Presença** e **Magia Verdadeira** seguem o glossário geral. **Papilio Magia** conserva o nome próprio. O departamento da Torre do Relógio aparece como **Departamento de Direito**.
- Em *Apocrypha*, a identificação da classe acompanha a personagem e a facção. A Archer Vermelha é Atalante. O Archer Negro é Quíron. A Berserker Negra é Frankenstein. O Berserker Vermelho é Spartacus.
- Nos Fantasmas Nobres, a glosa em português acompanha a leitura do nome. Foram mantidas as interrupções das falas de invocação e a marcação de leitura nos trechos com ruby. As propostas ausentes do glossário continuam provisórias.
- Em *Apocrypha* 3, a comparação com o japonês recuperou nomes, acentos e trechos em que a leitura se misturava à narração. No arquivo 034, os 37 mil seguidores de Amakusa são as vítimas do massacre.

## Como conferir a edição

A comparação entre tradução, pacote e EPUB abrangeu os 547 arquivos de leitura dos 19 volumes. Foram verificados os arquivos XML, os recursos do manifesto, a ordem de leitura, os destinos dos links internos e a integridade dos ZIPs. A importação local do leitor gerou o índice de busca e as posições de leitura dos 19 volumes.

Em *Apocrypha* 3 foram corrigidos o fechamento de uma divisão e os caminhos de duas folhas de estilo em dois capítulos. No volume 4 foram recuperados 39 caminhos de imagens, seis links de leitura e as declarações XML afetadas.

**Exceção de validação em Apocrypha 5.** O validador acusa falta de `../images/00015.jpeg` nos arquivos 021 e 025. Nas duas passagens o original usa a imagem de um caractere japonês, com classe `gaiji`, dentro do verbo traduzido como “usurpar”. O arquivo de imagem permanece no EPUB. As duas ocorrências foram conferidas antes da publicação com a opção `--forcar`. Qualquer outro erro exige nova conferência.

O verificador do vault apontou zero erros e 148 avisos. Foram preservados os travessões de abertura para revisão em contexto, o texto japonês de créditos e títulos, a leitura “Master of Babel” e a referência cinematográfica com “Mystery”. Os registros de revisão integral em `REVISAO.md` ficam a cargo dos revisores de cada capítulo.
