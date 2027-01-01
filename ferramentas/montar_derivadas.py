"""Monta as quatro edições de volume único sem depender do PDF ou de ferramentas externas."""
from pathlib import Path
import os
import tempfile
import xml.etree.ElementTree as ET
import zipfile

RAIZ = Path(__file__).resolve().parents[1]
FONTES = RAIZ / "obras" / "derivadas"
DESTINO = RAIZ / "publicados" / "derivadas"


def montar(pasta, destino):
    opf = pasta / "OEBPS" / "content.opf"
    pacote = ET.parse(opf)
    itens = pacote.findall(".//{*}manifest/{*}item")
    recursos = {item.attrib["id"]: opf.parent / item.attrib["href"] for item in itens}
    if not recursos or len(recursos) != len(itens):
        raise ValueError(f"Manifesto vazio ou com IDs repetidos em {opf}")
    for ref in pacote.findall(".//{*}spine/{*}itemref"):
        if ref.attrib["idref"] not in recursos:
            raise ValueError(f"Seção desconhecida em {opf}: {ref.attrib['idref']}")

    arquivos = [pasta / "META-INF/container.xml", opf, *recursos.values()]
    for arquivo in arquivos:
        if not arquivo.resolve().is_relative_to(pasta.resolve()) or not arquivo.is_file():
            raise ValueError(f"Arquivo inválido ou ausente: {arquivo}")
        if arquivo.suffix in {".xml", ".xhtml", ".ncx"}:
            ET.parse(arquivo)

    destino.mkdir(exist_ok=True, parents=True)
    saida = destino / f"{pasta.name}-pt-br.epub"
    with tempfile.TemporaryDirectory(dir=destino) as temp:
        novo = Path(temp) / saida.name
        with zipfile.ZipFile(novo, "w") as livro:
            livro.writestr(zipfile.ZipInfo("mimetype"), b"application/epub+zip")
            for arquivo in arquivos:
                entrada = zipfile.ZipInfo(arquivo.relative_to(pasta).as_posix())
                entrada.create_system = 3
                entrada.external_attr = 0o100644 << 16
                livro.writestr(entrada, arquivo.read_bytes(), zipfile.ZIP_DEFLATED, 9)
        os.replace(novo, saida)
    print(saida.name)


if __name__ == "__main__":
    obras = sorted(FONTES.glob("*/OEBPS/content.opf"))
    if not obras:
        raise SystemExit("Nenhuma edição encontrada.")
    for obra in obras:
        montar(obra.parent.parent, DESTINO)
