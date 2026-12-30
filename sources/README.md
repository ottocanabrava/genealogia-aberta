# Catálogo de fontes

Feito por `fontes.py paginas` a partir de [catalog.jsonl](catalog.jsonl). Não edite à mão. A ficha completa de cada fonte, com restrições e notas, está lá.

233 fontes. Os cartórios de registro civil do país estão em [registry-offices.csv](registry-offices.csv): use `fontes.py cartorios --municipio NOME`.

"Não verificada" quer dizer que ninguém testou a pesquisa. O endereço pode até abrir. "?" é o que não se sabe.

## Atalhos

| Procuro | Use |
|---|---|
| nascimento | PUB0001, PUB0002, PUB0020, PUB0021, PUB0028, PUB0076, PUB0079, PUB0080, PUB0084, PUB0085, PUB0136, PUB0145, PUB0149, PUB0158, PUB0222, PUB0224 |
| casamento | PUB0001, PUB0002, PUB0020, PUB0025, PUB0026, PUB0027, PUB0028, PUB0076, PUB0080, PUB0084, PUB0085, PUB0101, PUB0136, PUB0145, PUB0149, PUB0150, PUB0151, PUB0153, PUB0156, PUB0158, PUB0168, PUB0173, PUB0207, PUB0208, PUB0214, PUB0215, PUB0222, PUB0224, PUB0227, PUB0229 |
| obito | PUB0001, PUB0002, PUB0007, PUB0008, PUB0020, PUB0025, PUB0026, PUB0027, PUB0028, PUB0076, PUB0079, PUB0080, PUB0084, PUB0085, PUB0127, PUB0132, PUB0136, PUB0139, PUB0145, PUB0149, PUB0150, PUB0151, PUB0153, PUB0156, PUB0158, PUB0168, PUB0173, PUB0175, PUB0178, PUB0179, PUB0180, PUB0181, PUB0182, PUB0183, PUB0184, PUB0185, PUB0186, PUB0187, PUB0188, PUB0189, PUB0208, PUB0214, PUB0215, PUB0222, PUB0224, PUB0227, PUB0229 |
| batismo | PUB0001, PUB0025, PUB0026, PUB0027, PUB0101, PUB0149, PUB0150, PUB0151, PUB0153, PUB0156, PUB0168, PUB0173, PUB0207, PUB0208, PUB0213, PUB0214, PUB0215, PUB0227, PUB0229 |
| imigracao | PUB0001, PUB0016, PUB0017, PUB0020, PUB0021, PUB0023, PUB0025, PUB0026, PUB0027, PUB0029, PUB0030, PUB0031, PUB0087, PUB0095, PUB0116, PUB0118, PUB0119, PUB0130, PUB0131, PUB0151, PUB0152, PUB0154, PUB0167, PUB0203, PUB0204, PUB0205, PUB0212, PUB0216, PUB0218, PUB0219, PUB0221, PUB0223, PUB0225, PUB0226, PUB0230, PUB0231 |
| judicial | PUB0001, PUB0011, PUB0012, PUB0013, PUB0016, PUB0017, PUB0018, PUB0020, PUB0021, PUB0025, PUB0058, PUB0084, PUB0100, PUB0111, PUB0112, PUB0118, PUB0123, PUB0124, PUB0125, PUB0133, PUB0144, PUB0157, PUB0166, PUB0172, PUB0198, PUB0200, PUB0221 |
| notarial | PUB0001, PUB0011, PUB0012, PUB0013, PUB0017, PUB0021, PUB0084, PUB0089, PUB0102, PUB0111, PUB0117, PUB0134, PUB0208 |

| Estado | Fontes próprias |
|---|---|
| AL | PUB0160 |
| BA | PUB0010, PUB0011, PUB0012, PUB0015, PUB0056, PUB0099, PUB0102, PUB0103, PUB0105, PUB0233 |
| CE | PUB0135, PUB0136, PUB0161, PUB0202 |
| DF | PUB0115 |
| ES | PUB0087, PUB0093, PUB0116 |
| GO | PUB0125, PUB0126, PUB0162, PUB0163 |
| MA | PUB0121 |
| MG | PUB0016, PUB0018, PUB0049, PUB0074, PUB0080, PUB0090, PUB0091, PUB0092, PUB0097, PUB0111, PUB0112, PUB0113, PUB0114, PUB0122, PUB0138, PUB0180, PUB0198, PUB0199, PUB0200, PUB0201 |
| MS | PUB0164, PUB0181 |
| MT | PUB0120 |
| PE | PUB0014, PUB0039, PUB0110, PUB0117 |
| PI | PUB0134, PUB0165 |
| PR | PUB0071, PUB0088, PUB0118, PUB0124, PUB0127, PUB0128, PUB0129, PUB0179 |
| RJ | PUB0021, PUB0033, PUB0053, PUB0059, PUB0074, PUB0079, PUB0085, PUB0095, PUB0137, PUB0168, PUB0169, PUB0170, PUB0171, PUB0172, PUB0203 |
| RO | PUB0166 |
| RS | PUB0083, PUB0084, PUB0130, PUB0131, PUB0142 |
| SC | PUB0119, PUB0123, PUB0167, PUB0210 |
| SE | PUB0013, PUB0038, PUB0101, PUB0104 |
| SP | PUB0009, PUB0017, PUB0018, PUB0022, PUB0036, PUB0037, PUB0071, PUB0076, PUB0077, PUB0078, PUB0082, PUB0086, PUB0094, PUB0100, PUB0132, PUB0133, PUB0173, PUB0174, PUB0175, PUB0176, PUB0177, PUB0178, PUB0182, PUB0183, PUB0184, PUB0185, PUB0186, PUB0187, PUB0188, PUB0189, PUB0197 |

| Instituição | Fontes |
|---|---|
| arquivo estadual | PUB0011, PUB0016, PUB0017, PUB0022, PUB0026, PUB0027, PUB0071, PUB0084, PUB0087, PUB0088, PUB0095, PUB0115, PUB0116, PUB0117, PUB0118, PUB0119, PUB0120, PUB0121, PUB0122, PUB0130, PUB0151, PUB0158, PUB0160, PUB0161, PUB0162, PUB0164, PUB0165, PUB0207, PUB0208, PUB0213, PUB0216, PUB0218, PUB0223, PUB0224 |
| arquivo municipal | PUB0086, PUB0094, PUB0103, PUB0131, PUB0163, PUB0167, PUB0169, PUB0174, PUB0175, PUB0176, PUB0177 |
| arquivo nacional | PUB0020, PUB0021, PUB0024, PUB0025, PUB0028, PUB0029, PUB0053, PUB0054, PUB0059, PUB0061, PUB0063, PUB0085, PUB0107, PUB0140, PUB0155, PUB0204, PUB0205, PUB0221, PUB0222, PUB0227, PUB0232 |
| biblioteca | PUB0015, PUB0032, PUB0033, PUB0035, PUB0040, PUB0041, PUB0042, PUB0045, PUB0046, PUB0047, PUB0052, PUB0065, PUB0068, PUB0070, PUB0096, PUB0098, PUB0099, PUB0128, PUB0194, PUB0195, PUB0196, PUB0228 |
| cartorio | PUB0076, PUB0077, PUB0078 |
| central registro civil | PUB0002, PUB0003, PUB0080, PUB0081, PUB0083, PUB0089 |
| instituicao religiosa | PUB0009, PUB0010, PUB0090, PUB0091, PUB0092, PUB0093, PUB0156, PUB0168, PUB0171, PUB0173, PUB0215 |
| outra | PUB0006, PUB0018, PUB0019, PUB0023, PUB0030, PUB0034, PUB0039, PUB0048, PUB0050, PUB0051, PUB0055, PUB0060, PUB0062, PUB0066, PUB0072, PUB0073, PUB0075, PUB0100, PUB0101, PUB0106, PUB0109, PUB0110, PUB0113, PUB0114, PUB0126, PUB0129, PUB0132, PUB0134, PUB0135, PUB0137, PUB0144, PUB0146, PUB0148, PUB0150, PUB0154, PUB0157, PUB0159, PUB0170, PUB0178, PUB0179, PUB0180, PUB0181, PUB0182, PUB0183, PUB0184, PUB0185, PUB0186, PUB0187, PUB0188, PUB0190, PUB0191, PUB0192, PUB0193, PUB0197, PUB0201, PUB0202, PUB0203, PUB0206, PUB0210, PUB0211, PUB0212, PUB0214, PUB0217, PUB0219, PUB0220, PUB0225, PUB0226, PUB0229, PUB0230, PUB0231 |
| plataforma privada | PUB0001, PUB0007, PUB0008, PUB0036, PUB0037, PUB0043, PUB0127, PUB0138, PUB0139, PUB0143, PUB0147, PUB0149, PUB0189, PUB0200 |
| tribunal | PUB0004, PUB0012, PUB0013, PUB0014, PUB0056, PUB0058, PUB0079, PUB0082, PUB0112, PUB0123, PUB0124, PUB0125, PUB0136, PUB0145, PUB0166, PUB0172 |
| universidade | PUB0005, PUB0031, PUB0038, PUB0044, PUB0049, PUB0057, PUB0064, PUB0067, PUB0069, PUB0074, PUB0097, PUB0102, PUB0104, PUB0105, PUB0108, PUB0111, PUB0133, PUB0141, PUB0142, PUB0152, PUB0153, PUB0198, PUB0199, PUB0209, PUB0233 |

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
| PUB0132 | [Consulta de sepultados de Sorocaba](https://sepultados.sorocaba.sp.gov.br/) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0136 | [Planilha de cartórios do Ceará](https://www.tjce.jus.br/corregedoria/extrajudicial/whatsapp-business-serventias-extrajudiciais/) | CE | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0139 | [CNF Brasil, falecidos](https://www.falecidosnobrasil.org.br/) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0145 | [Justiça Aberta do CNJ](https://justicaaberta.cnj.jus.br/) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0150 | [Tombo.pt](https://tombo.pt) | Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0151 | [Arquivo Distrital do Porto](https://pesquisa.adporto.arquivos.pt) | Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0153 | [Repositório Genealógico Nacional](https://porgener.csarmento.uminho.pt/) | Portugal | quase tudo antes de 1912 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0156 | [Arquivo Diocesano de Zamora](https://www.diocesisdezamora.es/) | Espanha | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0158 | [Livros paroquiais e civis do sul da Ucrânia (МЕТРИКА)](https://archive.od.gov.ua/main/elektronnyj-arhiv-fondy-opysy-dokumenty/proekt-metpyka-metrychni-knygy-on-lajn/) | Ucrânia | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0168 | [Arquivo da Cúria Metropolitana do Rio de Janeiro](https://catedral.com.br/arquivo-da-curia/) | RJ | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0171 | [Mosteiro de São Bento do Rio de Janeiro](https://www.mosteirodesaobentorio.org.br/) | RJ | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0173 | [Arquivo da Cúria Diocesana de Jundiaí](https://dj.org.br/) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0178 | [Chevra Kadisha de São Paulo, sepultamentos](https://www.chevrakadisha.org.br/localize) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0179 | [Obituários e sepultamentos de Londrina](https://acesf.londrina.pr.gov.br/index.php/servicos-online/consulta-local-de-sepultamento) | PR | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0180 | [Consulta cemiterial de Uberlândia](http://ciclo7.uberlandia.mg.gov.br/ciclo7/consultasepultosel.do?evento=x&fwPlc=s) | MG | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0181 | [Consulta cemiterial de Campo Grande](http://apl01.pmcg.ms.gov.br/scsweb/search.jsp) | MS | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0182 | [Consulta cemiterial de Araras](https://araras.sp.gov.br/falecimentos/) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0183 | [Consulta cemiterial de Jaú](http://www.jau.sp.gov.br/cemiterio/) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0184 | [Consulta cemiterial de Mogi das Cruzes](https://online.mogidascruzes.sp.gov.br/servicos/?page=servicos/pc&p=cemw020&op=sepultado) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0185 | [Consulta cemiterial de Nova Odessa](http://smarapd.novaodessa.sp.gov.br/smarit/#!/consultafalecido) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0186 | [Consulta cemiterial de São José dos Campos](https://www.urbam.com.br/falecido) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0187 | [Consulta cemiterial de Vargem Grande do Sul](https://www.vgsul.sp.gov.br/buscaCemiterio.php) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0188 | [Livros de sepultamento de Botucatu](https://smarapd.botucatu.sp.gov.br/smarit/#!/consultafalecido) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0189 | [Obituários de várias cidades paulistas, Funerária Flamboyant](http://www.funerariaflamboyant.com.br/cadastro/grid_obito/) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0207 | [Arquivo Regional da Madeira](https://abm.madeira.gov.pt/acesso-aos-documentos/arquivos/) | Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0208 | [Arquivo Distrital de Vila Real](http://www.advrl.org.pt/documentacao/pesquisa_navv2.html) | Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0213 | [Nati in Trentino](https://www.natitrentino.mondotrentino.net/) | Itália | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0214 | [Matricula Online](https://data.matricula-online.eu/en/) | Áustria, Alemanha, Polônia, Eslovênia, Itália | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0215 | [Archion, livros da Igreja Evangélica alemã](https://www.archion.de/) | Alemanha | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0217 | [Pommerscher Greif, banco de dados da Pomerânia](https://www.pommerscher-greif.de/greif-index.html) | Alemanha, Polônia | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0220 | [GenTeam](https://www.genteam.at/en/) | Áustria, Alemanha, Eslováquia | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0222 | [FranceArchives](https://francearchives.fr/en/) | França | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0224 | [Arquivos dos Pireneus Atlânticos](http://earchives.le64.fr/archives-en-ligne/etat-civil-search-form.html) | França | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0227 | [ArhiNET, Arquivo Nacional da Croácia](http://arhinet.arhiv.hr/search.aspx?TableId=5) | Croácia | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0229 | [Genealogia da Ucrânia, catálogo](https://genealogia.com.ua/) | Ucrânia | desconhecido | pesquisa no site | ? | ? | ? | não verificada |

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
| PUB0117 | [Arquivo Público de Pernambuco](https://www.arquivopublico.pe.gov.br) | PE | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0120 | [Arquivo Público de Mato Grosso](https://www.apmt.mt.gov.br) | MT | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0121 | [Arquivo Público do Maranhão](https://apem.cultura.ma.gov.br) | MA | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0122 | [AtoM do Arquivo Público Mineiro](https://atom.arquivopublico.mg.gov.br) | MG | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0123 | [AtoM do Tribunal de Justiça de Santa Catarina](https://atom.tjsc.jus.br/index.php/informationobject/browse) | SC | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0124 | [Museu da Justiça do Paraná, processos históricos](https://www.tjpr.jus.br/processos-historicos-museu) | PR | 1711 a 1993 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0125 | [AtoM do Tribunal de Justiça de Goiás](https://atom.tjgo.jus.br) | GO | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0133 | [Centro de Memória da Unicamp](https://atom.cmu.unicamp.br/index.php/informationobject/browse) | SP | 1793 a 1990 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0144 | [BNM Digital](https://bnmdigital.mpf.mp.br) | Brasil | 1964 a 1979 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0157 | [Inquisição portuguesa, listas de autos da fé](https://www.sephardi.org.uk) | Portugal | 1565 a 1781 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0160 | [Arquivo Público de Alagoas](http://arquivopublico.al.gov.br/) | AL | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0161 | [Arquivo Público do Ceará](https://www.secult.ce.gov.br/2013/01/02/arquivo-publico/) | CE | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0162 | [Arquivo Histórico do Estado de Goiás](https://www.cultura.go.gov.br/centros-culturais/todas-as-unidades/2241-arquivo-historico-estadual.html) | GO | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0164 | [Arquivo Público de Mato Grosso do Sul](http://www.fundacaodecultura.ms.gov.br/arquivo-publico-estadual-de-mato-grosso-do-sul-ape/) | MS | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0165 | [Arquivo Público do Piauí](http://www.arquivopublico.pi.gov.br/) | PI | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0166 | [Centro de Documentação Histórica de Rondônia](https://sites.google.com/tjro.jus.br/ccdh/p%C3%A1gina-inicial) | RO | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0169 | [Arquivo Geral da Cidade do Rio de Janeiro](http://www.rio.rj.gov.br/web/arquivogeral/principal) | RJ | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0172 | [Museu da Justiça do Rio de Janeiro](http://www4.tjrj.jus.br/acervo/) | RJ | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0198 | [Arquivo da Comarca do Rio das Mortes](https://documenta.direito.ufmg.br/) | MG | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0200 | [Índice de inventários de comarcas mineiras](https://www.origines.com.br/wp-content/uploads/2018/05/inventarios-minas-gerais.pdf) | MG | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0232 | [Arquivo Histórico Ultramarino](https://digitarq.ahu.arquivos.pt/) | Portugal, Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |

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
| PUB0116 | [Arquivo Público do Espírito Santo](https://ape.es.gov.br) | ES | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0118 | [Arquivo Público do Paraná](https://www.administracao.pr.gov.br/ArquivoPublico) | PR | 1854 a 1984 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0119 | [Arquivo Público de Santa Catarina](https://acervo.arquivopublico.sc.gov.br) | SC | 1820 a 1933 (imigrantes) | pesquisa no site | ? | ? | ? | não verificada |
| PUB0130 | [Catálogo de imigração do Arquivo Histórico do RS](https://acervos.cultura.rs.gov.br/downloads/br-rs-ahrs-img.pdf) | RS | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0131 | [Arquivo Histórico Municipal de Caxias do Sul](https://arquivomunicipal.caxias.rs.gov.br/) | RS | 1875 a 1882 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0152 | [Passaportes do norte de Portugal para o Brasil](https://www.remessas.cepese.pt/remessas/mod/itsdatabase/view.php?n=1&v=1) | Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0154 | [Índice de passaportes dos Açores](https://saojorgegenealogy.org/resources/passports/) | Portugal | 1832 a 1908 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0167 | [Listas de imigrantes de Joinville](https://www.joinville.sc.gov.br/publicacoes/listas-de-imigrantes-de-joinville/) | SC | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0190 | [ASBRAP, arquivos do exterior](https://www.asbrap.org.br/index.php?mpg=03.04.01) | Brasil | desconhecido | pesquisa no site | ? | não | não | funciona |
| PUB0203 | [Vapores que chegaram ao Rio de Janeiro](https://imigracao.duobox.com.br/) | RJ | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0204 | [Desembarques, base do Arquivo Nacional](http://bases.an.gov.br/rv/Menu_Externo/) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0205 | [Movimentação de portugueses no Brasil, 1808 a 1842](http://www.an.gov.br/baseluso/menu/menu.php) | Brasil, Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0212 | [CISEI, emigração italiana](http://www.ciseionline.it/2012/pt_index.asp) | Itália | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0216 | [Listas de passageiros de Bremen](https://www.passagierlisten.de/) | Alemanha | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0218 | [Emigração de Baden e Württemberg](https://www.auswanderer-bw.de/) | Alemanha | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0219 | [Emigração da Renânia-Palatinado](https://www.auswanderung-rlp.de/startseite.html) | Alemanha | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0221 | [PARES, arquivos da Espanha](http://pares.mcu.es/ParesBusquedas20/catalogo/description/122153) | Espanha | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0223 | [Arquivos da Gironda, Bordeaux](https://archives.gironde.fr/archive/recherche/) | França | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0225 | [Ashiato, navios de imigração japonesa](https://imigrantes.ubik.com.br/) | Brasil, Japão | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0226 | [Lista de imigrantes libaneses, Consulado do Líbano](http://riodejaneiro.mfa.gov.lb/riodejaneiro/portuguese/lista-dos-antepassados-imigrantes-ao-brasil-e-recuperac) | Brasil, Líbano | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0230 | [Museu da Emigração Tcheca para o Brasil](https://www.emigrationmuseum.cz/pt-br/) | Tchéquia, Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0231 | [Emigração do Valais ao Brasil](https://www.emigration-valais.ch/en/1819-first-wave-emigration-brazil-128.html) | Suíça, Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |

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
| PUB0126 | [Jornais do IHGG](https://hemeroteca.ihgg.org) | GO | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0127 | [Memória Paraná (Gazeta do Povo)](https://memoriaparana.com.br/) | PR | 1919 a 2017 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0148 | [Arquivo.pt](https://arquivo.pt/) | Portugal, Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0175 | [Arquivo Municipal de São José do Rio Preto, jornais](https://www.riopreto.sp.gov.br/arquivomunicipal/) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0228 | [Biblioteca Digital da Eslovênia](https://www.dlib.si/) | Eslovênia | desconhecido | pesquisa no site | ? | ? | ? | não verificada |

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
| PUB0128 | [Pergamum da Biblioteca Pública do Paraná](https://www.pergamum.bpp.pr.gov.br/) | PR | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0129 | [Instituto Histórico e Geográfico do Paraná, documentos](https://ihgpr.com.br/documents.php) | PR | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0135 | [Instituto do Ceará, revista](https://www.institutodoceara.org.br) | CE | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0137 | [Genealogia Fluminense](http://www.marcopolo.pro.br/genealogia1/paginas/publ_rj.shtml) | RJ | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0141 | [Obras raras da UFRJ](https://bdor.sibi.ufrj.br/) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0147 | [Geneanet](https://pt.geneanet.org) | Brasil, França | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0191 | [ASBRAP, institutos históricos e geográficos](https://www.asbrap.org.br/index.php?mpg=03.04.02) | Brasil | desconhecido | pesquisa no site | ? | não | não | funciona |
| PUB0192 | [ASBRAP, livros on-line](https://www.asbrap.org.br/index.php?mpg=03.04.05) | Brasil | desconhecido | pesquisa no site | ? | não | não | funciona |
| PUB0194 | [Manuscritos genealógicos de Manso de Lima](https://purl.pt/38132) | Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0195 | [Nobiliário de Felgueiras Gaio](http://purl.pt/12151) | Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0196 | [Pedatura Lusitana](https://purl.pt/12118) | Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0197 | [Genealogia Paulistana, de Silva Leme](http://www.arvore.net.br/Paulistana/index.htm) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0201 | [Revista do IHGMG](https://ihgmg.org/revista/) | MG | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0202 | [Livros de genealogia de famílias cearenses](http://www.familiascearenses.com.br/) | CE | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0209 | [Genealogias de Portugal e Açores, Universidade do Minho](http://www.ghp.ics.uminho.pt/genealogias.html) | Portugal | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0210 | [Instituto de Genealogia de Santa Catarina](http://www.ingesc.org.br/) | SC | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0233 | [Acervos UNEB](https://acervos.uneb.br/) | BA | desconhecido | pesquisa no site | ? | ? | ? | não verificada |

## Registros profissionais e militares

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0052 | [Almanaque militar e do Ministério da Guerra](https://memoria.bn.gov.br/DocReader/docreader.aspx?bib=829676) | Brasil | 1857 a 1859 neste título | pesquisa no site | sim | não | não | funciona, com restrição |
| PUB0053 | [Arquivo Histórico do Exército](https://www.ahex.eb.mil.br) | Rio de Janeiro | séculos 18 a 20 | só recebe pedido | não | ? | ? | não verificada |
| PUB0054 | [Arquivo Histórico Militar](https://arquivohistorico.exercito.pt) | Lisboa | séculos 17 a 20 | pesquisa no site | em parte | ? | ? | fora do ar |
| PUB0055 | [Portal da FEB](https://portalfeb.com.br) | Brasil | 1943 a 1945 | pesquisa no site | em parte | não | não | não verificada |
| PUB0056 | [TRT da 5ª Região, memória](https://www.trt5.jus.br) | Salvador | a partir de 1941 | só recebe pedido | ? | ? | ? | não verificada |
| PUB0057 | [CPDOC](https://cpdoc.fgv.br) | Brasil | a partir de 1930 | pesquisa no site | sim | não | não | não verificada |
| PUB0142 | [Fichas da Delegacia do Trabalho do RS](https://wp.ufpel.edu.br/acervosdocumentaisndh/delegacia-regional-do-trabalho/) | RS | 1933 a 1968 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0155 | [Arquivo Geral Militar de Guadalajara](https://patrimoniocultural.defensa.gob.es) | Espanha | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0170 | [Arquivo da Casa de Oswaldo Cruz (Base Arch)](https://www.coc.fiocruz.br/index.php/pt/patrimonio-cultural/acervo-arquivistico) | RJ | desconhecido | pesquisa no site | ? | ? | ? | não verificada |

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
| PUB0115 | [Arquivo Público do Distrito Federal](https://www.arquivopublico.df.gov.br) | DF | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0134 | [Acervo digital do INTERPI](https://biblioteca.interpi.pi.gov.br/Terras-war/acervo-apresentacao.xhtml) | PI | 1854 a 1908 (registro de terras) | pesquisa no site | ? | ? | ? | não verificada |
| PUB0138 | [Minhas Origens, listas nominativas](https://minhasorigens.com.br) | MG | quase todas de 1831 e 1832 | pesquisa no site | ? | ? | ? | não verificada |
| PUB0140 | [DIBRARQ, diretório de arquivos](https://dibrarq.arquivonacional.gov.br/) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0143 | [ViaCEP](https://viacep.com.br) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0146 | [GCatholic, dioceses do Brasil](https://gcatholic.org/dioceses/country/BR) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0149 | [Record Atlas](https://recordatlas.org) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0159 | [ASBRAP, lista de arquivos brasileiros](https://www.asbrap.org.br/index.php?mpg=03.04.04) | Brasil | desconhecido | pesquisa no site | ? | não | não | funciona |
| PUB0163 | [Arquivo Histórico Digital de Catalão](https://arquivohistoricodigitalcatalao.com/) | GO | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0174 | [Fundação Pró-Memória de São Carlos](https://www.promemoria.saocarlos.sp.gov.br/index.html) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0176 | [Arquivo Público e Histórico de Rio Claro](https://aphrioclaro.sp.gov.br/) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0177 | [Dicionário de Ruas de São Paulo](https://dicionarioderuas.prefeitura.sp.gov.br/) | SP | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0193 | [ASBRAP, sites de auxílio à pesquisa](https://www.asbrap.org.br/index.php?mpg=03.04.07) | Brasil | desconhecido | pesquisa no site | ? | não | não | funciona |
| PUB0199 | [Censos de Minas Gerais da década de 1830, Cedeplar](http://poplin.cedeplar.ufmg.br/) | MG | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0206 | [Old Maps Online](https://www.oldmapsonline.org/) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |
| PUB0211 | [História do Café, fazendas e povoados](https://historiadocafe.com.br/) | Brasil | desconhecido | pesquisa no site | ? | ? | ? | não verificada |

## História oral

| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |
|---|---|---|---|---|---|---|---|---|
| PUB0072 | [Museu da Pessoa](https://museudapessoa.org) | Brasil | séculos 20 e 21 | pesquisa no site | sim | não | não | não verificada |
| PUB0073 | [Associação Brasileira de História Oral](https://www.historiaoral.org.br) | Brasil | séculos 20 e 21 | só informação e contato | não | não | não | não verificada |
| PUB0074 | [Laboratório de História Oral e Imagem](https://www2.ufjf.br/labhoi/) | RJ, MG | séculos 20 e 21 | só informação e contato | não | ? | não | não verificada |
| PUB0075 | Acervo da própria família | vários países | memória de até quatro gerações | só recebe pedido | não | não | não | não verificada |
