<img src="docs/imagens/capa.png" alt="Genealogia Aberta, Open Genealogy" width="100%">

# Genealogia Aberta (Open Genealogy)

**An open framework for genealogical research, document analysis, source evaluation and family history preservation.**

[Português](README.md)

**The tree is only the beginning. Behind each name there may be a town, a record, a journey and a story nobody tells anymore.**

<img src="docs/imagens/mesa.jpg" alt="Desk with a notebook, magnifying glass, key and old letters. A handwritten note reads: Rita, 1895. Who were her parents? Where did they come from?" width="100%">

It was built in Brazil, for Brazilian records, and the guides are in Portuguese. The method, the data format and the tools work for any family.

## Three ideas
1. **Every family link has proof, or says it has none.** Fact, inference and hypothesis never mix.
2. **A search that found nothing is still recorded.** Zero results do not prove a record does not exist.
3. **Your family does not live here.** The method is public. The archive is yours, in a separate folder.

## The Family Atlas
<img src="docs/imagens/atlas-historia.jpg" alt="A guided story step, with the baptism record and a map beside the text. Fictional family." width="100%">

Your archive becomes something people can explore: a tree that opens one branch at a time, an ancestor fan chart, maps, a timeline, documents and guided stories. Every statement links to its evidence, and conflicting versions stay side by side. It is a plain HTML page: no server, no internet, no install beyond Python 3.9. Relatives can send back a memory or a correction from a person's page. The interface is in Portuguese.

When the direct line stops, `ga.py pontes` lists family groups with no proven link and the clues they share. It does not conclude kinship. `ga.py duvidas` lists the doubtful readings still open in your transcriptions.

An existing tree can be imported from GEDCOM into an empty archive, with everything marked as unconfirmed.

Try it with the fictional family:
```
git clone https://github.com/ottocanabrava/genealogia-aberta
cd genealogia-aberta
python3 scripts/atlas.py gerar tests/example-archive
```
Start your own:
```
python3 scripts/atlas.py comecar ../private-family-archive
```

## What is inside
- [Methodology](methodology/README.md) based on the Genealogical Proof Standard.
- [Research guides](research-guides/README.md) for Brazilian civil, church, press, immigration and court records, plus one for [Minas Gerais](research-guides/minas-gerais.md).
- [Catalog](sources/README.md) of 233 sources, plus the official list of civil registry offices.
- [Enslaved and freed people](research-guides/escravizados-e-libertos.md) (in Portuguese): step by step, sources in Bahia, Sergipe and Minas Gerais, and how to download.
- [Eight agents](agents) and [seven skills](skills) for Claude Code. All of it also works without AI.

## Privacy
Nothing is published by these tools. Living people are stored by name and family links only. The Atlas has three editions: researcher, family and public. Living people never appear in the public one. Known limits are [listed](docs/limitacoes.md).

## Credits
Some helper scripts and part of the catalog come from [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil). Details in [reference-project](reference-project/README.md). [MIT](LICENSE) license. Some method ideas were inspired by Steve Little's [Open-Genealogy](https://github.com/DigitalArchivst/Open-Genealogy); no text was copied. The example photos were made with AI and show no real person or place.
