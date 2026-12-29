# Catálogo de fontes

Feito por `fontes.py paginas` a partir de [catalog.jsonl](catalog.jsonl). Não edite à mão. A ficha completa de cada fonte, com restrições e notas, está lá.

114 fontes. Os cartórios de registro civil do país estão em [registry-offices.csv](registry-offices.csv): use `fontes.py cartorios --municipio NOME`.

"Não verificada" quer dizer que ninguém testou a pesquisa. O endereço pode até abrir. "?" é o que não se sabe.

## Atalhos

| Procuro | Use |
|---|---|
| nascimento | PUB0001, PUB0002, PUB0020, PUB0021, PUB0028, PUB0076, PUB0079, PUB0080, PUB0084, PUB0085 |
| casamento | PUB0001, PUB0002, PUB0020, PUB0025, PUB0026, PUB0027, PUB0028, PUB0076, PUB0080, PUB0084, PUB0085, PUB0101 |
| obito | PUB0001, PUB0002, PUB0007, PUB0008, PUB0020, PUB0025, PUB0026, PUB0027, PUB0028, PUB0076, PUB0079, PUB0080, PUB0084, PUB0085 |
| batismo | PUB0001, PUB0025, PUB0026, PUB0027, PUB0101 |
| imigracao | PUB0001, PUB0016, PUB0017, PUB0020, PUB0021, PUB0023, PUB0025, PUB0026, PUB0027, PUB0029, PUB0030, PUB0031, PUB0087, PUB0095 |
| judicial | PUB0001, PUB0011, PUB0012, PUB0013, PUB0016, PUB0017, PUB0018, PUB0020, PUB0021, PUB0025, PUB0058, PUB0084, PUB0100, PUB0111, PUB0112 |
| notarial | PUB0001, PUB0011, PUB0012, PUB0013, PUB0017, PUB0021, PUB0084, PUB0089, PUB0102, PUB0111 |

| Estado | Fontes próprias |
|---|---|
| BA | PUB0010, PUB0011, PUB0012, PUB0015, PUB0056, PUB0099, PUB0102, PUB0103, PUB0105 |
| ES | PUB0087, PUB0093 |
| MG | PUB0016, PUB0018, PUB0049, PUB0074, PUB0080, PUB0090, PUB0091, PUB0092, PUB0097, PUB0111, PUB0112, PUB0113, PUB0114 |
| PE | PUB0014, PUB0039, PUB0110 |
| PR | PUB0071, PUB0088 |
| RJ | PUB0021, PUB0033, PUB0053, PUB0059, PUB0074, PUB0079, PUB0085, PUB0095 |
| RS | PUB0083, PUB0084 |
| SE | PUB0013, PUB0038, PUB0101, PUB0104 |
| SP | PUB0009, PUB0017, PUB0018, PUB0022, PUB0036, PUB0037, PUB0071, PUB0076, PUB0077, PUB0078, PUB0082, PUB0086, PUB0094, PUB0100 |

| Instituição | Fontes |
|---|---|
| arquivo estadual | PUB0011, PUB0016, PUB0017, PUB0022, PUB0026, PUB0027, PUB0071, PUB0084, PUB0087, PUB0088, PUB0095 |
| arquivo municipal | PUB0086, PUB0094, PUB0103 |
| arquivo nacional | PUB0020, PUB0021, PUB0024, PUB0025, PUB0028, PUB0029, PUB0053, PUB0054, PUB0059, PUB0061, PUB0063, PUB0085, PUB0107 |
| biblioteca | PUB0015, PUB0032, PUB0033, PUB0035, PUB0040, PUB0041, PUB0042, PUB0045, PUB0046, PUB0047, PUB0052, PUB0065, PUB0068, PUB0070, PUB0096, PUB0098, PUB0099 |
| cartorio | PUB0076, PUB0077, PUB0078 |
| central registro civil | PUB0002, PUB0003, PUB0080, PUB0081, PUB0083, PUB0089 |
| instituicao religiosa | PUB0009, PUB0010, PUB0090, PUB0091, PUB0092, PUB0093 |
| outra | PUB0006, PUB0018, PUB0019, PUB0023, PUB0030, PUB0034, PUB0039, PUB0048, PUB0050, PUB0051, PUB0055, PUB0060, PUB0062, PUB0066, PUB0072, PUB0073, PUB0075, PUB0100, PUB0101, PUB0106, PUB0109, PUB0110, PUB0113, PUB0114 |
| plataforma privada | PUB0001, PUB0007, PUB0008, PUB0036, PUB0037, PUB0043 |
| tribunal | PUB0004, PUB0012, PUB0013, PUB0014, PUB0056, PUB0058, PUB0079, PUB0082, PUB0112 |
| universidade | PUB0005, PUB0031, PUB0038, PUB0044, PUB0049, PUB0057, PUB0064, PUB0067, PUB0069, PUB0074, PUB0097, PUB0102, PUB0104, PUB0105, PUB0108, PUB0111 |

## Registros civis e religiosos

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0001 | [FamilySearch](https://www.familysearch.org/pt/) | vários países | séculos 16 a 21, conforme a coleção | pesquisa no site | sim | sim | não | funciona, com restrição |
| PUB0002 | [Registro Civil, pedido de certidão](https://www.registrocivil.org.br/) | Brasil | desde a criação de cada cartório; em geral, 1889 em diante | pesquisa no site | sim | sim | sim | funciona, com restrição |
| PUB0003 | [Cartórios do Brasil](https://transparencia.registrocivil.org.br/cartorios) | Brasil | atual | só informação e contato | não | não | não | funciona |
| PUB0004 | [Justiça Aberta](https://www.cnj.jus.br/corregedoriacnj/justica-aberta/) | Brasil | atual | só informação e contato | não | não | não | não verificada |
| PUB0005 | [Slave Societies Digital Archive](https://archive.slavesocieties.org/) | vários países | séculos 16 a 19 | imagens para folhear, sem busca por nome | em parte | não | não | não verificada |
| PUB0006 | [Catholic Hierarchy](https://www.catholic-hierarchy.org/country/dbr.html) | vários países | todas | só informação e contato | não | não | não | não verificada |
| PUB0007 | [BillionGraves](https://billiongraves.com) | vários países | séculos 19 a 21 | pesquisa no site | sim | sim | em parte | não verificada |
| PUB0008 | [Find a Grave](https://www.findagrave.com) | vários países | séculos 18 a 21 | pesquisa no site | sim | não | não | não verificada |
| PUB0009 | [Arquivo da Cúria Metropolitana de São Paulo](https://arquisp.org.br/arquivo-metropolitano/) | São Paulo | séculos 17 a 20 | só recebe pedido | não | ? | ? | funciona |
| PUB0010 | [Laboratório Eugênio Veiga](https://www.ucsal.br/lev/) | Salvador | séculos 16 a 20 | só recebe pedido | não | ? | ? | não verificada |
| PUB0076 | [Registro Civil de Santos, 1º Subdistrito](http://www.registrosantos.com.br/consulta.html) | Santos | 02/01/1993 em diante; os antigos entram aos poucos | pesquisa no site | sim | não | não | funciona |
| PUB0077 | [Registro Civil de Santos, 2º Subdistrito (Cartório Monte Bello)](https://rc2santos.com.br) | Santos | não informado no site | só informação e contato | não | não | ? | funciona |
| PUB0078 | [Registro Civil da Liberdade, São Paulo, 2º Subdistrito](https://registroliberdade.com.br/servicos/busca/) | São Paulo | não informado no site | só recebe pedido | não | ? | ? | funciona |
| PUB0079 | [Banco de Nascimentos e Óbitos do Rio de Janeiro](https://www3.tjrj.jus.br/PORTALEXTRAJUDICIAL/CNO) | RJ | de 01/08/2007 em diante | pesquisa no site | sim | não | não | funciona, com restrição |
| PUB0080 | [e-Civil, central de Minas Gerais](https://registrocivilminas.org.br/e-civil/) | MG | não informado na página | pesquisa no site | sim | sim | ? | funciona, com restrição |
| PUB0081 | [Meu Registro](https://meuregistro.org.br) | Brasil | não informado na página | só recebe pedido | não | sim | ? | funciona, com restrição |
| PUB0082 | [Busca de registro civil nos cartórios paulistas](https://www.tjsp.jus.br/UtilidadePublica/UtilidadePublica/BuscaDocumentosRegistroCivil) | SP | não informado na página | só recebe pedido | não | não | sim | funciona |
| PUB0083 | [Central de busca do registro civil do Rio Grande do Sul](https://www.tjrs.jus.br/novo/processos-e-servicos/servicos-extrajudiciais/central-de-busca-do-registro-civil-das-pessoas-naturais/) | RS | desconhecido | só recebe pedido | não | ? | ? | não verificada |
| PUB0084 | [Arquivo Público do Estado do Rio Grande do Sul](https://buscadocumentos.apers.rs.gov.br/) | Porto Alegre | registro civil de 1929 a 1975; habilitações de 1890 a 1985 | pesquisa no site | ? | não | ? | funciona em parte |
| PUB0085 | [Registro civil da cidade do Rio de Janeiro, livros-talões](https://www.gov.br/arquivonacional/pt-br/servicos/acervos/copy_of_acervos-mais-consultados/registro-civil-da-cidade-do-rio-de-janeiro) | Rio de Janeiro | 1929 a 1961, com falhas | pesquisa no site | em parte | em parte | não | funciona em parte |
| PUB0086 | [Sepultamentos nos cemitérios de São Paulo](https://prefeitura.sp.gov.br/web/cultura/w/arquivo_historico/servicos/pesquisa-registro-cemiterios) | São Paulo | 1858 a 1977 | só recebe pedido | não | não | em parte | funciona |
| PUB0090 | [Arquivo Eclesiástico da Arquidiocese de Mariana](https://arqmariana.com.br/arquidiocese/arquivo) | Mariana | desconhecido | só informação e contato | não | ? | ? | não verificada |
| PUB0091 | [Livros da Cúria de Itabira e Coronel Fabriciano](https://dioceseitabira.org.br/acervo-de-livros-de-registros-na-curia-diocesana/) | Itabira, Coronel Fabriciano | 1827 em diante, conforme a paróquia | só informação e contato | não | não | ? | funciona |
| PUB0092 | [Arquivo Eclesiástico de Divinópolis](https://diocesedivinopolis.org.br/arquivo-eclesiastico/) | Divinópolis | desconhecido | só recebe pedido | não | ? | ? | funciona |
| PUB0093 | [Centro de Documentação da Arquidiocese de Vitória](https://www.aves.org.br/pesquisa-no-centro-de-documentacao-na-mitra/) | Vitória | desconhecido | só recebe pedido | não | ? | ? | não verificada |
| PUB0094 | [Fundação Arquivo e Memória de Santos](https://www.fundasantos.org.br) | Santos | século 19 e 20 | só recebe pedido | não | ? | ? | não verificada |
| PUB0098 | [Cadastro de Cartórios do Brasil, 1964](https://archive.org/details/cadastrodecartri1964depa) | Brasil | 1964 | pesquisa no site | em parte | não | não | funciona |

## Documentos judiciais e cartoriais

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0011 | [Arquivo Público do Estado da Bahia, bases de dados](https://www.ba.gov.br/fpc/base-de-dados) | Salvador | séculos 17 a 20 | pesquisa no site | sim | não | não | funciona |
| PUB0012 | [Acervo histórico do Tribunal de Justiça da Bahia](https://acervo.tjba.jus.br/ConsultaWeb) | BA | 1915 a 2007 | pesquisa no site | sim | não | não | funciona |
| PUB0013 | [Arquivo Judiciário de Sergipe](https://acervo.tjse.jus.br/) | Aracaju | séculos 17 a 20 | pesquisa no site | em parte | não | não | funciona |
| PUB0014 | [Memorial da Justiça de Pernambuco](https://portal.tjpe.jus.br) | Recife | séculos 18 a 20 | só recebe pedido | ? | ? | ? | não verificada |
| PUB0015 | [Escrituras da Bahia, EAP703](https://eap.bl.uk/project/EAP703) | BA | 1664 a 1911 | imagens para folhear, sem busca por nome | não | não | não | não verificada |
| PUB0016 | [Arquivo Público Mineiro](http://www.siaapm.cultura.mg.gov.br) | Belo Horizonte | séculos 18 a 20 | pesquisa no site | em parte | não | não | funciona |
| PUB0017 | [Arquivo Público do Estado de São Paulo](https://www.arquivoestado.sp.gov.br/apesp/servicos/cidadao/consulta-acervo) | São Paulo | séculos 16 a 20 | pesquisa no site | em parte | não | não | não verificada |
| PUB0018 | [Projeto Compartilhar](http://www.projetocompartilhar.org/) | SP, MG | séculos 16 a 19 | pesquisa no site | em parte | não | não | não verificada |
| PUB0019 | [SIGEF e certificação de imóveis rurais](https://sigef.incra.gov.br) | Brasil | séculos 20 e 21 | pesquisa no site | não | ? | não | não verificada |
| PUB0089 | [CENSEC, central dos cartórios de notas](https://censec.org.br) | Brasil | desconhecido | pesquisa no site | ? | sim | ? | não verificada |
| PUB0099 | [Registro de terras da Bahia, índices impressos nos Anais do Arquivo Público](https://archive.org/details/anais-apeb) | BA | 1815 e 1854 a 1860 | pesquisa no site | sim | não | não | funciona |
| PUB0102 | [Banco de cartas de alforria da Bahia](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/LIIZXU) | BA | 1800 a 1850 | pesquisa no site | ? | não | não | não verificada |
| PUB0103 | [Arquivo Público Municipal de Rio de Contas](https://ammmrc.blogspot.com/2011/08/historico-do-arquivo-publico-de-rio-de.html) | Rio de Contas | 1724 a 2004 | só informação e contato | ? | não | não | não verificada |
| PUB0106 | [Itamaraty Digital](https://atom.itamaraty.gov.br/index.php/informationobject/browse?topLod=0&query=) | Brasil | séculos 18 e 19 | pesquisa no site | em parte | não | não | funciona |
| PUB0111 | [Casa Setecentista de Mariana](https://casasetecentista.lampeh.ufv.br/catalogo) | MG | 1713 a 1920 (1º Ofício) | pesquisa no site | ? | ? | ? | não verificada |
| PUB0112 | [Acervo Minas Justiça](https://acervominasjustica.tjmg.jus.br/index.php/) | MG | desconhecida | pesquisa no site | sim | ? | ? | não verificada |

## Imigração e deslocamentos

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0020 | [SIAN](https://sian.an.gov.br) | Brasil | séculos 16 a 20 | pesquisa no site | em parte | sim | não | funciona, com restrição |
| PUB0021 | [Bases de dados do Arquivo Nacional](https://www.gov.br/arquivonacional/pt-br/servicos/bases-de-dados/bases) | RJ | séculos 18 a 20 | pesquisa no site | sim | ? | não | não verificada |
| PUB0022 | [Museu da Imigração, acervo digital](https://museudaimigracao.org.br/) | São Paulo | 1882 a 1978 | pesquisa no site | sim | ? | não | fora do ar |
| PUB0023 | [Statue of Liberty, Ellis Island](https://www.statueofliberty.org/arrival-search/) | Nova York | 1820 a 1957 | pesquisa no site | sim | sim | em parte | não verificada |
| PUB0024 | [Portal Português de Arquivos](https://portal.arquivos.pt) | Portugal | séculos 13 a 20 | pesquisa no site | em parte | não | não | fora do ar |
| PUB0025 | [Digitarq](https://digitarq.arquivos.pt) | Portugal | séculos 12 a 20 | pesquisa no site | em parte | não | não | funciona |
| PUB0026 | [Arquivo e Biblioteca da Madeira](https://arquivo-abm.madeira.gov.pt) | Funchal | séculos 16 a 20 | pesquisa no site | em parte | não | não | não verificada |
| PUB0027 | [Arquivos dos Açores](https://arquivos.azores.gov.pt) | Portugal | séculos 16 a 20 | pesquisa no site | em parte | não | não | não verificada |
| PUB0028 | [Antenati](https://antenati.cultura.gov.it) | Itália | 1806 a 1945, conforme a província | pesquisa no site | em parte | não | não | não verificada |
| PUB0029 | [PARES](https://pares.cultura.gob.es) | Espanha | séculos 12 a 20 | pesquisa no site | em parte | não | não | não verificada |
| PUB0030 | [Arolsen Archives](https://collections.arolsen-archives.org) | Alemanha | 1933 a 1960 | pesquisa no site | sim | não | não | não verificada |
| PUB0031 | [SlaveVoyages](https://www.slavevoyages.org) | vários países | 1514 a 1866 | pesquisa no site | em parte | não | não | não verificada |
| PUB0087 | [Projeto Imigrantes Espírito Santo](https://imigrantes.es.gov.br/) | ES | séculos 19 e 20 | pesquisa no site | sim | não | não | funciona |
| PUB0088 | [Imigrantes do Paraná](https://www.parana.pr.gov.br/servicos/Servicos/Pesquisas/Pesquisar-registro-de-imigrantes-bO3v9vNm) | Paranaguá, Curitiba | 1876 a 1879 e 1885 a 1896 | pesquisa no site | sim | não | não | fora do ar |
| PUB0095 | [Arquivo Público do Estado do Rio de Janeiro](https://www.aperj.rj.gov.br) | Rio de Janeiro | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0108 | [Enslaved.org](https://enslaved.org/) | vários países | tráfico e escravidão no Atlântico | pesquisa no site | em parte | não | não | não verificada |

## Imprensa e publicações históricas

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0032 | [Hemeroteca Digital Brasileira](https://memoria.bn.gov.br/hdb/uf.aspx) | Brasil | 1808 em diante | pesquisa no site | sim | não | não | funciona, com restrição |
| PUB0033 | [Almanak Laemmert](https://memoria.bn.gov.br/DocReader/docreader.aspx?bib=313394) | RJ | 1844 a 1940 | pesquisa no site | sim | não | não | funciona, com restrição |
| PUB0034 | [Diário Oficial da União](https://www.in.gov.br/consulta) | Brasil | 1990 em diante no site oficial | pesquisa no site | sim | não | não | não verificada |
| PUB0035 | [Internet Archive](https://archive.org/advancedsearch.php) | vários países | todos | pesquisa no site | sim | não | não | funciona |
| PUB0036 | [Acervo Folha](https://acervo.folha.com.br) | São Paulo | 1921 em diante | pesquisa no site | sim | sim | sim | não verificada |
| PUB0037 | [Acervo Estadão](https://acervo.estadao.com.br) | São Paulo | 1875 em diante | pesquisa no site | sim | sim | sim | não verificada |
| PUB0038 | [Jornais de Sergipe](https://jornaisdesergipe.ufs.br) | SE | séculos 19 e 20 | imagens para folhear, sem busca por nome | não | não | não | funciona |
| PUB0039 | [Companhia Editora de Pernambuco, acervo](https://acervo.cepe.com.br/) | Recife | séculos 19 a 21 | pesquisa no site | em parte | ? | ? | não verificada |
| PUB0100 | [Diário Oficial de São Paulo, busca por palavra](https://www.imprensaoficial.com.br/DO/BuscaDO2001_11_2.aspx) | SP | busca por palavra de 2001 em diante; edições antigas por data | pesquisa no site | sim | não | não | funciona |

## Livros e pesquisa acadêmica

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0040 | [Biblioteca Digital Brasileira de Teses e Dissertações](https://bdtd.ibict.br) | Brasil | a partir dos anos 1980 | pesquisa no site | sim | não | não | não verificada |
| PUB0041 | [SciELO](https://www.scielo.br) | vários países | a partir dos anos 1990 | pesquisa no site | sim | não | não | não verificada |
| PUB0042 | [SciELO Livros](https://books.scielo.org) | Brasil | a partir dos anos 1990 | pesquisa no site | sim | não | em parte | não verificada |
| PUB0043 | [Google Livros](https://books.google.com.br) | vários países | todos | pesquisa no site | sim | não | em parte | não verificada |
| PUB0044 | [Biblioteca Brasiliana Guita e José Mindlin](https://digital.bbm.usp.br) | Brasil | séculos 16 a 20 | pesquisa no site | em parte | não | não | funciona |
| PUB0045 | [Biblioteca Digital do Senado](https://www2.senado.leg.br/bdsf) | Brasil | séculos 16 a 21 | pesquisa no site | em parte | não | não | não verificada |
| PUB0046 | [Biblioteca Digital da Câmara](https://bd.camara.leg.br) | Brasil | séculos 19 a 21 | pesquisa no site | em parte | não | não | não verificada |
| PUB0047 | [Memória Estatística do Brasil](https://archive.org/details/memoriaestatisticadobrasil) | Brasil | séculos 19 e 20 | pesquisa no site | sim | não | não | não verificada |
| PUB0048 | [Revista do Instituto Histórico e Geográfico Brasileiro](https://www.ihgb.org.br) | Brasil | 1839 em diante | pesquisa no site | em parte | não | não | não verificada |
| PUB0049 | [Cedeplar](https://cedeplar.ufmg.br) | MG | séculos 18 a 20 | pesquisa no site | em parte | não | não | não verificada |
| PUB0050 | [Colégio Brasileiro de Genealogia](https://cbg.org.br) | Brasil | séculos 16 a 20 | pesquisa no site | em parte | em parte | em parte | não verificada |
| PUB0051 | [ASBRAP](https://www.asbrap.org.br) | Brasil | séculos 16 a 20 | pesquisa no site | em parte | não | em parte | funciona |
| PUB0097 | [Repositório da UFMG](https://repositorio.ufmg.br/server/api/discover/search/objects?query=) | MG | teses recentes sobre todas as épocas | pesquisa no site | em parte | não | não | funciona |
| PUB0101 | [Edise, livros digitais gratuitos](https://iose.se.gov.br/edise) | SE | livros recentes sobre os séculos 18 a 20 | pesquisa no site | não | não | não | funciona |
| PUB0104 | [Repositório Institucional da UFS](https://ri.ufs.br/simple-search?query=) | SE | séculos 17 a 20 | pesquisa no site | em parte | não | não | funciona |
| PUB0105 | [Repositório Institucional da UFBA](https://repositorio.ufba.br) | BA | séculos 17 a 20 | pesquisa no site | em parte | não | não | funciona, com restrição |
| PUB0107 | [Biblioteca Digital do Arquivo Nacional (BDAN)](https://bdan.an.gov.br) | Brasil | desconhecido | pesquisa no site | ? | não | não | não verificada |
| PUB0109 | [Parentesco](https://www.parentesco.com.br/index.php?mpg=09.00.00&ver=por) | Brasil | desconhecida | pesquisa no site | sim | ? | ? | não verificada |
| PUB0110 | [Genealogia Pernambucana, livros](https://www.genealogiapernambucana.com.br/livros.asp) | PE | desconhecida | pesquisa no site | sim | ? | ? | não verificada |
| PUB0113 | [Eu sou de Minas, dispensas matrimoniais](https://www.eusoudeminas.com.br/dispensas-matrimoniais) | MG | séculos 19 e 20, por amostra | imagens para folhear, sem busca por nome | não | não | não | não verificada |

## Registros profissionais e militares

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0052 | [Almanaque militar e do Ministério da Guerra](https://memoria.bn.gov.br/DocReader/docreader.aspx?bib=829676) | Brasil | 1857 a 1859 neste título | pesquisa no site | sim | não | não | funciona, com restrição |
| PUB0053 | [Arquivo Histórico do Exército](https://www.ahex.eb.mil.br) | Rio de Janeiro | séculos 18 a 20 | só recebe pedido | não | ? | ? | não verificada |
| PUB0054 | [Arquivo Histórico Militar](https://arquivohistorico.exercito.pt) | Lisboa | séculos 17 a 20 | pesquisa no site | em parte | ? | ? | fora do ar |
| PUB0055 | [Portal da FEB](https://portalfeb.com.br) | Brasil | 1943 a 1945 | pesquisa no site | em parte | não | não | não verificada |
| PUB0056 | [TRT da 5ª Região, memória](https://www.trt5.jus.br) | Salvador | a partir de 1941 | só recebe pedido | ? | ? | ? | não verificada |
| PUB0057 | [CPDOC](https://cpdoc.fgv.br) | Brasil | a partir de 1930 | pesquisa no site | sim | não | não | não verificada |

## História marítima

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0058 | [Tribunal Marítimo](https://www.marinha.mil.br/tm/) | Brasil | 1934 em diante | pesquisa no site | em parte | não | não | funciona, com restrição |
| PUB0059 | [Diretoria do Patrimônio Histórico e Documentação da Marinha](https://www.marinha.mil.br/dphdm/) | Rio de Janeiro | séculos 18 a 20 | só recebe pedido | não | ? | ? | não verificada |
| PUB0060 | [uboat.net](https://uboat.net) | vários países | 1939 a 1945 | pesquisa no site | em parte | não | não | funciona |
| PUB0061 | [Listas de tripulantes dos Estados Unidos](https://www.archives.gov/research/immigration) | Estados Unidos | séculos 19 e 20 | só informação e contato | em parte | em parte | em parte | não verificada |
| PUB0062 | [Lloyd's Register Heritage](https://heritage.lrfoundation.org.uk) | vários países | 1760 em diante | pesquisa no site | não | não | não | não verificada |
| PUB0063 | [1915 Crew Lists](https://1915crewlists.rmg.co.uk) | Reino Unido | 1915 | pesquisa no site | sim | não | não | não verificada |
| PUB0064 | [Maritime History Archive](https://mha.mun.ca) | Canadá | 1863 a 1938 e outros anos | pesquisa no site | não | não | em parte | fora do ar |

## Geografia histórica

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0065 | [IBGE, biblioteca](https://biblioteca.ibge.gov.br) | Brasil | séculos 19 a 21 | pesquisa no site | não | não | não | não verificada |
| PUB0066 | [IBGE Cidades](https://cidades.ibge.gov.br) | Brasil | todas | pesquisa no site | não | não | não | não verificada |
| PUB0067 | [Atlas Digital da América Lusa](https://atlas.cliomatica.com) | Brasil | 1500 a 1822 | pesquisa no site | não | não | não | fora do ar |
| PUB0068 | [Biblioteca Nacional Digital, cartografia](https://bndigital.bn.gov.br) | Brasil | séculos 16 a 20 | pesquisa no site | não | não | não | não verificada |
| PUB0069 | [David Rumsey Map Collection](https://www.davidrumsey.com) | vários países | séculos 16 a 20 | pesquisa no site | não | não | não | não verificada |
| PUB0070 | [Projeto Resgate](https://resgate.bn.gov.br) | Brasil | séculos 16 a 19 | pesquisa no site | em parte | não | não | funciona, com restrição |
| PUB0071 | [Maços de população](https://web.arquivoestado.sp.gov.br/web/digitalizado/textual/macos_populacao) | SP, PR | 1765 a 1866 | imagens para folhear, sem busca por nome | não | não | não | não verificada |
| PUB0096 | [IBGE, fichas de formação dos municípios](https://biblioteca.ibge.gov.br/visualizacao/dtb/minasgerais/teofilootoni.pdf) | Brasil | da criação do município a hoje | pesquisa no site | não | não | não | funciona |
| PUB0114 | [Eu sou de Minas, cemitérios históricos](https://www.eusoudeminas.com.br/cemiterios) | Moeda, Poté | séculos 20 e 21 | imagens para folhear, sem busca por nome | não | não | não | não verificada |

## História oral

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0072 | [Museu da Pessoa](https://museudapessoa.org) | Brasil | séculos 20 e 21 | pesquisa no site | sim | não | não | não verificada |
| PUB0073 | [Associação Brasileira de História Oral](https://www.historiaoral.org.br) | Brasil | séculos 20 e 21 | só informação e contato | não | não | não | não verificada |
| PUB0074 | [Laboratório de História Oral e Imagem](https://www2.ufjf.br/labhoi/) | RJ, MG | séculos 20 e 21 | só informação e contato | não | ? | não | não verificada |
| PUB0075 | Acervo da própria família | vários países | memória de até quatro gerações | só recebe pedido | não | não | não | não verificada |
