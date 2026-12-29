"use strict";
/* Atlas Familiar. Lê os registros do arquivo e desenha as páginas. Sem dependências e sem rede. */
const D = JSON.parse(document.getElementById("dados").textContent);
const C = D.config, $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const pesquisa = D.para === "pesquisador";

// ---------- texto seguro: tudo que entra num molde é escapado, menos outro molde ----------
class Cru { constructor(t) { this.t = t; } toString() { return this.t; } }
const esc = v => v instanceof Cru ? v.t : Array.isArray(v) ? v.map(esc).join("") : v == null || v === false ? "" : String(v).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const h = (s, ...v) => new Cru(s.reduce((a, p, i) => a + esc(v[i - 1]) + p));
const junta = (itens, sep = ", ") => itens.map((x, i) => i ? h`${sep}${x}` : x);
const limpo = t => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
const conta = (n, um, varios) => `${n} ${n === 1 ? um : varios}`;

// ---------- índices ----------
const R = new Map();
for (const t of ["people", "events", "documents", "evidence", "sources", "places", "narratives", "hypotheses", "conflicts", "questions", "clues", "searches", "relationships"]) for (const r of D[t] || []) R.set(r.id, r);
for (const d of D.documents) if (d.url_de) d.url = R.get(d.url_de).url; // mesma página, outro recorte
const pega = ids => (ids || []).map(i => R.get(i)).filter(Boolean);
const agrupa = (regs, campo) => { const m = new Map(); for (const r of regs) for (const k of [r[campo] || []].flat()) m.has(k) ? m.get(k).push(r) : m.set(k, [r]); return m; };
const ano = d => d ? +d.replace(/\D/, m => "~<>".includes(m) ? "" : m).slice(0, 4) : null;
const ordem = d => d.replace(/^[~<>]/, "");
D.events.sort((a, b) => ordem(a.data) < ordem(b.data) ? -1 : ordem(a.data) > ordem(b.data) ? 1 : 0);
const evDe = agrupa(D.events, "pessoas"), evEm = agrupa(D.events, "lugar"), docDe = agrupa(D.documents, "pessoas"), docEm = agrupa(D.documents, "lugar"), bioDe = agrupa(D.bios, "pessoas");
const paisDe = agrupa(D.relationships.filter(r => r.tipo !== "conjuge"), "para"), filhosDe = agrupa(D.relationships.filter(r => r.tipo !== "conjuge"), "de");
const casais = agrupa(D.relationships.filter(r => r.tipo === "conjuge").map(r => ({ ...r, quem: [r.de, r.para] })), "quem");
const FIRME = new Set(["fato_documentado", "relato_familiar", "evidencia_indireta", "inferencia"]);

const pais = (id, firme) => (paisDe.get(id) || []).filter(r => !firme || FIRME.has(r.nivel)).map(r => ({ p: R.get(r.de), r }));
const filhos = (id, firme) => { const v = new Set(); return (filhosDe.get(id) || []).filter(r => (!firme || FIRME.has(r.nivel)) && !v.has(r.para) && v.add(r.para)).map(r => ({ p: R.get(r.para), r })).sort((a, b) => (nasc(a.p) || 9999) - (nasc(b.p) || 9999)); };
const conjuges = id => {
  const m = new Map((casais.get(id) || []).map(r => [r.de === id ? r.para : r.de, r]));
  for (const f of filhos(id, true)) for (const q of pais(f.p.id, true)) if (q.p.id !== id && !m.has(q.p.id)) m.set(q.p.id, null);
  return [...m].map(([i, r]) => ({ p: R.get(i), r }));
};
const irmaos = id => { const v = new Map(); for (const q of pais(id, true)) for (const f of filhos(q.p.id, true)) if (f.p.id !== id) v.set(f.p.id, f); return [...v.values()]; };
const vida = (id, tipo) => (evDe.get(id) || []).find(e => e.tipo === tipo);
const nasc = p => ano((p.nascimento || vida(p.id, "nascimento") || {}).data), morte = p => ano((p.morte || vida(p.id, "obito") || {}).data);

// ---------- datas, níveis e nomes ----------
const MES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(" ");
function dataTxt(d) {
  if (!d) return "";
  const pre = { "~": "por volta de ", "<": "antes de ", ">": "depois de " }[d[0]] || "", [a, m, dia] = ordem(d).split("-");
  return pre + (dia ? `${+dia === 1 ? "1º" : +dia} de ` : "") + (m ? `${MES[m - 1]} de ` : "") + a;
}
const data = d => /^[~<>]/.test(d) ? h`<span class="incerta" title="data aproximada">${dataTxt(d)}</span>` : h`${dataTxt(d)}`;
const NIVEL = {
  corroborado: ["◉", "Corroborado", "Duas ou mais fontes diferentes dizem o mesmo."], fato_documentado: ["●", "Documentado", "Um documento lido diz isto."],
  relato_familiar: ["❝", "Relato da família", "Um parente contou. Falta papel."], evidencia_indireta: ["◐", "Evidência indireta", "Os papéis apontam, nenhum afirma por inteiro."],
  inferencia: ["∴", "Dedução", "Deduzido de dados firmes."], hipotese: ["◌", "Hipótese", "Explicação possível, ainda em teste."],
  contraditoria: ["≠", "Contradição", "As fontes dizem coisas diferentes."], nao_confirmada: ["?", "Não confirmado", "Está anotado, mas ninguém ligou a uma prova."], desconhecida: ["–", "Desconhecido", "Não se sabe."],
};
const nivelDe = r => r.nivel === "fato_documentado" && new Set(pega(r.evidencias).map(e => e.fonte).filter(Boolean)).size > 1 ? "corroborado" : r.nivel;
const nivel = r => { const n = nivelDe(r), [s, t] = NIVEL[n]; return h`<button type="button" class="nivel n-${r.nivel}" data-prova="${r.id}"><span aria-hidden="true">${s}</span> ${t}<span class="so-leitor">: ver a prova</span></button>`; };
const TIPO = { nascimento: "Nascimento", batismo: "Batismo", casamento: "Casamento", obito: "Óbito", residencia: "Moradia", viagem: "Viagem", migracao: "Migração", militar: "Registro militar", trabalho: "Trabalho", terra: "Terra e propriedade", justica: "Justiça", vida: "Outros fatos da vida", contexto: "Contexto histórico" };
const CLASSE = { documento_original: "Documento original", copia_de_trabalho: "Cópia de trabalho", captura_de_tela: "Captura de tela da consulta", transcricao: "Transcrição", ocr: "Leitura automática (OCR)", analise: "Análise, não é documento" };
const LIDO = { imagem: "na imagem", transcricao_automatica: "em transcrição automática", indice: "só no índice", livro: "em livro", nao_lido: "ainda não lido" };

const linkP = p => h`<a href="#/pessoa/${p.id}">${p.nome}</a>`;
const linkL = (id, nome, quando) => { const g = R.get(id); return g ? h`<a href="#/lugar/${id}${quando ? "?ano=" + ano(quando) : ""}">${nome || g.nome}</a>` : ""; };
function anos(p) {
  if (p.vivo) return "pessoa viva";
  const f = d => d ? { "~": "c. ", "<": "até ", ">": "após " }[d[0]] ? { "~": "c. ", "<": "até ", ">": "após " }[d[0]] + ano(d) : ano(d) : "";
  const n = f((p.nascimento || vida(p.id, "nascimento") || {}).data), m = f((p.morte || vida(p.id, "obito") || {}).data);
  return n && m ? `${n} a ${m}` : n ? `nasc. ${n}` : m ? `m. ${m}` : "";
}

// ---------- lugares ----------
const regiao = g => [g.pais, g.estado, g.municipio, g.nome].filter(Boolean);
const naRegiao = (id, alvo) => { const g = R.get(id); return !!g && (alvo.startsWith("r:") ? regiao(g).includes(alvo.slice(2)) : id === alvo || regiao(g).includes(R.get(alvo)?.nome)); };
const ponto = id => { const g = R.get(id); if (!g) return null; if (g.lat != null) return g; if (g.certeza) return null; const m = g.municipio && D.places.find(x => x.nome === g.municipio && x.lat != null); return m ? { ...g, lat: m.lat, lon: m.lon, aproximado: true } : null; };

// ---------- lugar em disputa: cada versão com a sua fonte, nenhuma escolhida ----------
const CERTEZA = { possivel: ["?", "Posição possível", "Alguém supõe que foi aqui. Falta prova."], contestado: ["≠", "Posição contestada", "As fontes discordam sobre o lugar."] };
const comPosicao = i => R.get(i)?.lat != null; // versão não pega emprestado o ponto do município
const comVersoes = ids => [...new Set(ids.flatMap(i => [i, ...(R.get(R.get(i)?.conflito)?.detalhes || []).map(x => x.lugar).filter(comPosicao)]).filter(Boolean))];
function versoesDe(c) {
  const noMapa = D.places.some(g => g.conflito === c.id);
  return h`<div class="versoes">${c.versoes.map((t, i) => {
    const x = c.detalhes?.[i] || {}, ditos = pega(x.evidencias).filter(e => e.palavras_exatas), fontes = fontesDe(x);
    return h`<div><h3>Versão ${i + 1}</h3><p>${t}</p>${ditos.map(e => h`<blockquote>“${e.palavras_exatas}”</blockquote>`)}<div class="miudo">${String(fontes) ? fontes : h`<p>${pesquisa ? "Sem fonte anotada." : "A fonte não aparece nesta versão."}</p>`}</div>${noMapa ? h`<p class="miudo">${comPosicao(x.lugar) ? h`No mapa: ${linkL(x.lugar)}` : "Fora do mapa: falta a posição."}</p>` : ""}</div>`;
  })}</div>${c.resolucao ? h`<p>${c.resolucao}</p>` : c.situacao === "aberto" ? h`<p class="miudo">Em aberto. A ordem das versões não quer dizer nada.</p>` : ""}`;
}
const disputa = g => { if (!g.certeza) return ""; const [s, t, x] = CERTEZA[g.certeza], c = R.get(g.conflito); return h`<section><h2><span aria-hidden="true">${s}</span> ${t}</h2><p class="aviso">${x}${g.lat == null ? " Sem posição na fonte, este lugar não vai ao mapa." : ""}</p>${c ? h`<p><strong>${c.assunto}</strong></p>${versoesDe(c)}` : h`<p class="miudo">${pesquisa ? "Ligue o conflito que mostra as versões." : "As versões não aparecem nesta edição do Atlas."}</p>`}</section>`; };

// ---------- ramos ----------
const sobe = (id, quais) => { const v = new Set([id]); for (const x of v) for (const { p, r } of pais(x, true)) if (!quais || r.tipo === quais) v.add(p.id); return v; };
const desce = id => { const v = new Set([id]); for (const x of v) for (const { p } of filhos(x, true)) v.add(p.id); return v; };
const RAMO = {
  nucleo: ["Núcleo da família", id => new Set([id, ...[pais(id, true), irmaos(id), conjuges(id), filhos(id, true)].flat().map(x => x.p.id)])],
  antepassados: ["Todos os antepassados", id => sobe(id)], paterna: ["Linha de pai em pai", id => sobe(id, "pai")], materna: ["Linha de mãe em mãe", id => sobe(id, "mae")],
  descendentes: ["Descendentes", desce],
};

// ---------- filtros, iguais em todas as páginas ----------
const lista = P => (P.get("gente") || "").split(",").filter(i => R.has(i));
function escolhidas(P) {
  const g = new Set(lista(P)), s = P.get("sobrenome"), n = +P.get("geracao");
  return p => (!g.size || g.has(p.id)) && (!s || p.sobrenomes.some(x => limpo(x) === limpo(s))) && (!n || p.geracao === n);
}
function eventos(P) {
  const ok = escolhidas(P), solta = !P.get("gente") && !P.get("sobrenome") && !P.get("geracao"), de = +P.get("de") || -9e9, ate = +P.get("ate") || 9e9, l = P.get("lugar"), t = P.get("tipo");
  return D.events.filter(e => (!t || (e.tipo || "vida") === t) && (e.ate ? ano(e.ate) : ano(e.data)) >= de && ano(e.data) <= ate && (!l || [e.lugar, e.lugar_de, ...(e.rota || [])].some(x => x && naRegiao(x, l)))
    && (e.tipo === "contexto" ? true : solta || pega(e.pessoas).some(ok)));
}
function pessoas(P) {
  const ok = escolhidas(P), corta = P.get("lugar") || P.get("tipo") || P.get("de") || P.get("ate"), q = limpo(P.get("q") || "");
  const com = corta && new Set(eventos(P).flatMap(e => e.pessoas || []));
  const de = +P.get("de"), ate = +P.get("ate"), so = !P.get("lugar") && !P.get("tipo");
  // num período, conta também quem estava vivo sem deixar registro nele
  return D.people.filter(p => ok(p) && (!q || limpo([p.nome, ...(p.variantes || []), ...(p.apelidos || [])].join(" ")).includes(q)) && (!corta || com.has(p.id) || (so && nasc(p) && morte(p) && nasc(p) <= (ate || 9e9) && morte(p) >= de)));
}
const unicos = a => [...new Set(a)].sort((x, y) => String(x).localeCompare(String(y), "pt", { numeric: true }));
const opcoes = (vals, atual, vazio) => h`<option value="">${vazio}</option>${vals.map(v => { const [k, t] = Array.isArray(v) ? v : [v, v]; return h`<option value="${k}" ${String(k) === String(atual || "") ? new Cru("selected") : ""}>${t}</option>`; })}`;
const nomesLista = new Cru('<datalist id="gente">' + D.people.map(p => `<option value="${esc(p.nome)} (${p.id})">`).join("") + "</datalist>");
function filtros(P, extra = "") {
  const lugares = [...unicos(D.places.flatMap(g => [g.pais, g.estado, g.municipio]).filter(Boolean)).map(r => ["r:" + r, r]), ...D.places.filter(g => !g.municipio || g.nome !== g.municipio).map(g => [g.id, g.nome])];
  const vistos = new Set(), semRepetir = lugares.filter(([, n]) => !vistos.has(n) && vistos.add(n)).sort((a, b) => a[1].localeCompare(b[1], "pt"));
  const g = lista(P), ligado = ["sobrenome", "geracao", "lugar", "tipo", "de", "ate"].some(k => P.get(k));
  return h`<details ${ligado || g.length ? new Cru("open") : ""}><summary>Filtrar</summary><form class="filtros" data-filtros>
    <input type="hidden" name="gente" value="${g.join(",")}">
    <label>Pessoa<input type="text" name="mais" list="gente" placeholder="Digite um nome" autocomplete="off"></label>
    <label>Sobrenome<select name="sobrenome">${opcoes(unicos(D.people.flatMap(p => p.sobrenomes)), P.get("sobrenome"), "Todos")}</select></label>
    <label>Geração<select name="geracao">${opcoes(unicos(D.people.map(p => p.geracao).filter(Boolean)).map(n => [n, `${n}ª`]), P.get("geracao"), "Todas")}</select></label>
    <label>Lugar<select name="lugar">${opcoes(semRepetir, P.get("lugar"), "Todos")}</select></label>
    <label>Acontecimento<select name="tipo">${opcoes(Object.entries(TIPO).filter(([k]) => D.events.some(e => (e.tipo || "vida") === k)), P.get("tipo"), "Todos")}</select></label>
    <fieldset><legend class="so-leitor">Período</legend><label>De<input type="number" name="de" min="1000" max="2100" value="${P.get("de")}"></label><label>Até<input type="number" name="ate" min="1000" max="2100" value="${P.get("ate")}"></label></fieldset>
    ${extra}</form>
    ${g.length ? h`<p class="fala">Só com: ${junta(pega(g).map(p => h`${p.nome} <a href="${troca(P, { gente: g.filter(x => x !== p.id).join(",") })}" aria-label="Tirar ${p.nome}">tirar</a>`))}</p>` : ""}
    ${ligado || g.length ? h`<p><a class="fala" href="#/${rota}">Limpar filtros</a></p>` : ""}</details>${nomesLista}`;
}
const troca = (P, novo, r = rota) => { const q = new URLSearchParams(P); for (const [k, v] of Object.entries(novo)) v ? q.set(k, v) : q.delete(k); return `#/${r}${q.size ? "?" + q : ""}`; };
const caminhos = P => h`<p class="acoes"><a class="botao" href="${troca(P, {}, "tempo")}">Ver no tempo</a><a class="botao" href="${troca(P, {}, "lugares")}">Ver no mapa</a><a class="botao" href="${troca(P, {}, "pessoas")}">Ver as pessoas</a></p>`;

// ---------- pedaços repetidos ----------
const folha = (titulo, sub, corpo, lado = "") => h`<div class="folha">${lado}<h1 tabindex="-1">${titulo}</h1>${sub ? h`<p class="sub">${sub}</p>` : ""}${corpo}</div>`;
const secao = (titulo, corpo) => corpo && String(esc(corpo)).trim() ? h`<section><h2>${titulo}</h2>${corpo}</section>` : "";
const vazio = (t, a) => h`<p class="aviso">${t} ${a}</p>`;
function assento(e, omite) {
  const outros = pega(e.pessoas).filter(p => p.id !== omite);
  return h`<li class="${e.tipo === "contexto" ? "contexto" : ""}"><span class="ao-lado">${data(e.data)}${e.ate ? h` até ${data(e.ate)}` : ""}</span>
    <p>${e.tipo === "contexto" ? h`Enquanto isso: ${e.descricao}` : h`<a href="#/acontecimento/${e.id}">${e.descricao}</a>`}</p>
    <p class="miudo">${e.lugar_de ? h`de ${linkL(e.lugar_de, e.lugar_de_nome, e.data)} para ` : ""}${linkL(e.lugar, e.lugar_nome, e.data)}${e.lugar && outros.length ? ". " : ""}${omite && outros.length ? h`Com ${junta(outros.map(linkP))}` : junta(outros.map(linkP))} ${e.tipo === "contexto" ? "" : nivel(e)}</p>${[...new Set(pega(pega(e.evidencias).map(x => x.documento)))].filter(d => d.recorte).map(d => peca(d))}</li>`;
}
const cronologia = (evs, omite, max = 150) => evs.length ? h`<ol class="assentos">${evs.slice(0, max).map(e => assento(e, omite))}</ol>${evs.length > max ? h`<p class="miudo">Mostrando ${max} de ${evs.length}. Use os filtros para chegar ao resto.</p>` : ""}` : "";
const nomeSolto = (p, r, extra) => h`<li>${linkP(p)} <span class="miudo">${extra ? extra + ". " : ""}${anos(p)} ${r && r.nivel ? nivel(r) : ""}</span></li>`;
const ILUSTRATIVA = "Imagem ilustrativa, não é registro da família";
const avisoIA = d => d.ilustrativa ? `. ${ILUSTRATIVA}. ${d.autoria || ""}` : "";
const altDe = d => `${d.ilustrativa ? ILUSTRATIVA + ": " : ""}${d.titulo}`;

// recorte de jornal: a borda só anda dentro da FOLGA, um papel em volta da área marcada, e por isso nunca come letra
const FOLGA = 20;
const sorte = t => { let s = 0; for (const c of t) s = Math.imul(s ^ c.charCodeAt(0), 16777619) + 1 | 0; return () => { s = s + 0x6D2B79F5 | 0; let x = Math.imul(s ^ s >>> 15, s | 1); x ^= x + Math.imul(x ^ x >>> 7, x | 61); return ((x ^ x >>> 14) >>> 0) / 2 ** 32; }; };
function bordas(id, rasgada) {
  const r = sorte(id), n = rasgada ? 22 : 2, canto = Array.from({ length: 4 }, () => 1 + r() * (rasgada ? 5 : 11));
  const lados = [0, 1, 2, 3].map(l => Array.from({ length: n }, (_, i) => {
    const reto = canto[l] + (canto[(l + 1) % 4] - canto[l]) * i / n, solto = Math.min(13, Math.max(1, reto + (rasgada ? (r() - .35) * 9 : (r() - .5) * 1.5)));
    return { p: (i + (rasgada && i ? r() * .7 - .35 : 0)) / n * 100, fora: solto, dentro: Math.min(FOLGA - 3, solto + (rasgada ? 1.5 + r() * 4 : 0)) };
  }));
  const forma = k => `polygon(${lados.flatMap((l, i) => l.map(x => { const v = x[k].toFixed(1), a = x.p.toFixed(1), z = (100 - x.p).toFixed(1), q = x.p ? "" : `${v}px`; return [`${q || a + "%"} ${v}px`, `calc(100% - ${v}px) ${q || a + "%"}`, `${q ? `calc(100% - ${q})` : z + "%"} calc(100% - ${v}px)`, `${v}px ${q ? `calc(100% - ${q})` : z + "%"}`][i]; })).join(",")})`;
  return { fora: forma("fora"), dentro: forma("dentro"), giro: ((r() < .5 ? -1 : 1) * (.5 + r() * .9)).toFixed(2) };
}
function recorte(d) {
  const c = d.recorte, l = c.direita - c.esquerda, a = c.base - c.topo, b = bordas(d.id, c.borda === "rasgada");
  const img = alt => h`<img src="${d.url}" alt="${alt}" style="width:${100 / l}%;left:${-c.esquerda / l * 100}%;top:${-c.topo / a * 100}%">`;
  return h`<a class="recorte ${c.borda} ${c.envelhecido ? "envelhecido" : ""}" href="#/documento/${d.id}" data-area="${l / a}" style="--giro:${b.giro}deg"><span class="fibra" style="clip-path:${b.fora}"></span><span class="fundo" aria-hidden="true" style="clip-path:${b.dentro}">${img("")}</span><span class="area">${img(`${d.ilustrativa ? ILUSTRATIVA + ": " : ""}${c.alt}`)}</span><span class="so-leitor">. Abrir a página inteira</span></a>`;
}
const ligaRecorte = el => { const i = $(".area img", el), mede = () => el.style.setProperty("--r", el.dataset.area * ((i.naturalWidth / i.naturalHeight) || (i.offsetWidth / i.offsetHeight) || 1)); i.complete ? mede() : i.addEventListener("load", mede, { once: true }); };
const escrito = (d, aberta) => !d.transcricao ? "" : aberta ? h`<p class="leitura">${d.transcricao}</p>` : h`<details><summary>O que está escrito</summary><p class="leitura">${d.transcricao}</p></details>`;
const origem = d => { const f = R.get(d.fonte); return h`${f ? h`De onde veio: ${fonteTxt(f)}. ` : ""}${d.autoria ? `Autoria: ${d.autoria}. ` : ""}${d.licenca ? `Licença: ${d.licenca}.` : ""}`; };
const peca = (d, { aberta, completa, some } = {}) => h`<figure ${some ? new Cru("hidden") : ""}>${d.recorte ? recorte(d) : h`<a class="inteira" href="#/documento/${d.id}"><img src="${d.url}" alt="${altDe(d)}"></a>`}<figcaption>${d.titulo}${d.data ? `, ${dataTxt(d.data)}` : completa ? ", sem data" : ""}${completa && d.ilustrativa ? h`. <strong>${ILUSTRATIVA}</strong>` : avisoIA(d)}${completa ? h`<br>${origem(d)}` : ""}${d.recorte ? escrito(d, aberta) : ""}</figcaption></figure>`;
const galeria = (ds, op) => !ds.length ? "" : h`<div class="galeria" data-galeria="0">${ds.map((d, i) => peca(d, { ...op, some: i > 0 }))}${ds.length > 1 ? h`<p class="passa"><button type="button" data-passa="-1">Imagem anterior</button><span aria-live="polite">1 de ${ds.length}</span><button type="button" data-passa="1">Próxima imagem</button></p>` : ""}</div>`;
const soImagem = ds => ds.filter(d => d.formato === "imagem");
const papel = d => d.recorte ? h`<li class="com-recorte">${recorte(d)}<a href="#/documento/${d.id}"><strong>${d.titulo}</strong></a><span class="miudo">${dataTxt(d.data) || "sem data"}${d.ilustrativa ? ". Ilustração" : ""}</span>${escrito(d)}</li>` : h`<li><a href="#/documento/${d.id}"><span class="previa">${d.formato === "imagem" ? h`<img loading="lazy" src="${d.url}" alt="${altDe(d)}">` : h`<span class="letra" style="display:block">${(d.transcricao || d.conteudo || d.ocr || "Abrir para ver").slice(0, 260)}</span>`}</span><strong>${d.titulo}</strong></a><span class="miudo">${dataTxt(d.data) || "sem data"}${d.ilustrativa ? ". Ilustração" : d.classe === "captura_de_tela" ? ". Captura de tela" : ""}</span></li>`;
const papeis = ds => ds.length ? h`<ul class="papeis">${ds.map(papel)}</ul>` : "";
const fonteTxt = f => h`${f.citacao || f.titulo}${f.instituicao && !(f.citacao || "").includes(f.instituicao) ? `, ${f.instituicao}` : ""}${/^https?:\/\//.test(f.url || "") ? h` <a href="${f.url}" rel="noreferrer noopener" target="_blank">abrir a fonte</a>` : ""}`;
const fontesDe = (...regs) => { const s = new Set(); for (const r of regs.flat()) for (const i of [r.fonte, ...(r.fontes || []), ...pega(r.evidencias).map(e => e.fonte)]) if (R.has(i)) s.add(i); return s.size ? h`<ul>${pega([...s]).map(f => h`<li>${fonteTxt(f)}</li>`)}</ul>` : ""; };

function prova(e, aqui) {
  const f = R.get(e.fonte), d = R.get(e.documento);
  return h`<h3>${e.afirmacao}</h3>${e.palavras_exatas ? h`<blockquote>“${e.palavras_exatas}”</blockquote>` : ""}
    <p class="miudo">Evidência ${e.tipo}. Quem informou ${{ primaria: "presenciou", secundaria: "ouviu de outros", indeterminada: "não se sabe se presenciou" }[e.informacao]}. Lido ${LIDO[e.lido]}.${f ? h` Fonte ${f.natureza}: ${fonteTxt(f)}.` : ""}</p>
    ${d && d.id !== aqui ? h`<p><a href="#/documento/${d.id}">Ver o documento: ${d.titulo}</a></p>` : ""}`;
}
function abreProva(id) {
  const r = R.get(id), n = nivelDe(r), [s, t, x] = NIVEL[n], es = pega(r.evidencias);
  const oQue = r.descricao || `${R.get(r.de).nome} e ${R.get(r.para).nome}: ${{ pai: "pai e filho(a)", mae: "mãe e filho(a)", conjuge: "casal" }[r.tipo]}`;
  $("#prova").innerHTML = h`<h2 id="prova-titulo">${oQue}</h2><p class="fala"><strong><span aria-hidden="true">${s}</span> ${t}.</strong> ${x}</p>
    ${es.length ? es.map(prova) : h`<p class="aviso">${pesquisa || r.nivel !== "fato_documentado" ? "Nenhuma evidência ligada a este registro." : "A prova existe, mas está reservada nesta versão."}</p>`}
    ${r.justificativa ? h`<p><strong>Por que se pensa isso:</strong> ${r.justificativa}</p>` : ""}${r.contra ? h`<p><strong>O que pesa contra:</strong> ${r.contra}</p>` : ""}${r.falta ? h`<p><strong>O que falta:</strong> ${r.falta}</p>` : ""}
    <p class="acoes"><button type="button" data-fecha>Fechar</button></p>`;
  $("#prova").showModal();
}

// ---------- mapa ----------
const merc = (lon, lat) => [(lon + 180) / .36, (1 - Math.log(Math.tan(Math.PI / 4 + Math.max(-80, Math.min(82, lat)) * Math.PI / 360)) / Math.PI) * 500];
let terra, costa;
// Nome no meio de cada país, só para a pessoa se situar.
const PAISES = [["Brasil", -52, -10], ["Estados Unidos", -98, 39], ["Canadá", -100, 57], ["México", -102, 24], ["Cuba", -79, 21.8], ["República Dominicana", -70.5, 18.9], ["Colômbia", -73, 4], ["Venezuela", -66, 7], ["Guiana", -59, 5], ["Suriname", -56, 4], ["Peru", -75, -10], ["Bolívia", -64.5, -17], ["Paraguai", -58.5, -23.3], ["Argentina", -65, -35], ["Uruguai", -56, -33], ["Chile", -71, -30], ["Portugal", -8, 39.7], ["Espanha", -3.7, 40], ["França", 2.5, 46.7], ["Itália", 12.5, 43], ["Alemanha", 10.3, 51], ["Reino Unido", -1.8, 52.8], ["Irlanda", -8, 53.2], ["Polônia", 19.4, 52], ["Ucrânia", 31.4, 49], ["Rússia", 45, 56], ["Turquia", 35, 39], ["Síria", 38.5, 35], ["Líbano", 35.9, 34], ["Marrocos", -6.5, 32], ["Senegal", -14.5, 14.5], ["Guiné-Bissau", -15, 12], ["Gana", -1.2, 7.8], ["Benim", 2.3, 9.5], ["Nigéria", 8, 9.5], ["Angola", 17.5, -12], ["Moçambique", 36, -17], ["Japão", 138.3, 36.3], ["China", 104, 35], ["Coreia do Sul", 128, 36.3]].map(([nome, lon, lat]) => ({ nome, xy: merc(lon, lat) }));
function contorno() {
  if (terra) return terra;
  costa = [];
  const M = JSON.parse($("#mundo").textContent), traço = (a, fecha) => { let x = 0, y = 0, s = ""; for (let i = 0; i < a.length; i += 2) { x += a[i]; y += a[i + 1]; const [u, v] = merc(x / M.escala, y / M.escala); costa.push([u, v]); s += (i ? "L" : "M") + u.toFixed(2) + " " + v.toFixed(2); } return s + (fecha ? "Z" : ""); };
  return terra = h`<path class="terra" fill-rule="evenodd" d="${M.terra.map(a => traço(a, true)).join("")}"/><path class="front" d="${M.fronteiras.map(a => traço(a)).join("")}"/>`;
}
const LINHA = { provada: "Paradas comprovadas; o traço só liga uma à outra", mudanca: "Mudança documentada; o caminho não se conhece", sequencia: "Ordem dos registros; não prova viagem direta" };
function linhasDe(evs, emOrdem) {
  const L = [], feitos = new Set(), incerto = i => !!R.get(i)?.certeza;
  for (const e of evs) if (e.lugar && e.lugar_de) {
    const certa = e.rota?.length && e.nivel === "fato_documentado";
    if (!certa && (incerto(e.lugar) || incerto(e.lugar_de))) continue; // até ponto em disputa, só a rota que o documento conta
    L.push({ tipo: certa ? "provada" : "mudanca", ids: certa ? [e.lugar_de, ...e.rota, e.lugar] : [e.lugar_de, e.lugar] });
    feitos.add(e.lugar_de + e.lugar);
  }
  if (emOrdem) evs.filter(e => e.lugar).reduce((a, e) => { if (incerto(e.lugar)) return null; if (a && a.lugar !== e.lugar && !feitos.has(a.lugar + e.lugar)) L.push({ tipo: "sequencia", ids: [a.lugar, e.lugar] }); return e; }, null);
  return L;
}
const losango = c => h`<path class="losango" d="M0-13L13 0L0 13L-13 0Z"/><text class="sinal" y="6" text-anchor="middle">${CERTEZA[c][0]}</text>`;
const legendaMapa = (L, ids = []) => { const t = new Set(L.map(l => l.tipo)), cs = new Set(comVersoes(ids).map(ponto).map(g => g?.certeza).filter(Boolean)); return t.size || cs.size ? h`<ul class="legenda">${Object.entries(LINHA).filter(([k]) => t.has(k)).map(([k, v]) => h`<li><svg aria-hidden="true" style="stroke:var(--margem);${{ provada: "", mudanca: "stroke-dasharray:9 6", sequencia: "stroke-dasharray:2 5;stroke-width:1.5" }[k]}"><path d="M0 6H40"/></svg>${v}</li>`)}${[...cs].map(c => h`<li><svg class="marca-lugar" aria-hidden="true" viewBox="-15 -15 30 30">${losango(c)}</svg>${CERTEZA[c][1]}: toque para ver as versões</li>`)}</ul>` : ""; };
const quadroMapa = (nos, L, rotulo, evs = []) => { const ids = comVersoes(nos), quando = Object.fromEntries([...evs].reverse().flatMap(e => [e.lugar_de, ...(e.rota || []), e.lugar].filter(Boolean).map(i => [i, ano(e.data)]))); return ids.some(ponto) ? h`<div class="mapa" role="group" aria-label="${rotulo}" data-quando="${JSON.stringify(quando)}" data-pontos="${ids.join(" ")}" data-linhas="${JSON.stringify(L)}"></div>` : ""; };
function ligaMapa(el) {
  const larg = el.clientWidth || 600, alt = el.clientHeight || 400, L = JSON.parse(el.dataset.linhas), quando = JSON.parse(el.dataset.quando);
  const P = [...new Set([...el.dataset.pontos.split(" "), ...L.flatMap(l => l.ids)])].map(ponto).filter(Boolean).map(g => ({ g, xy: merc(g.lon, g.lat) })), onde = new Map(P.map(p => [p.g.id, p.xy]));
  el.innerHTML = h`<svg><g class="base">${contorno()}</g><g class="linhas">${L.map(l => h`<path class="linha ${l.tipo}"/>`)}</g><g aria-hidden="true">${PAISES.map(p => h`<text class="pais">${p.nome}</text>`)}</g><g>${P.map(({ g }) => h`<a class="ponto ${g.aproximado ? "aprox" : ""}" href="#/lugar/${g.id}${quando[g.id] ? "?ano=" + quando[g.id] : ""}" aria-label="${g.nome}${g.certeza ? ", " + CERTEZA[g.certeza][1].toLowerCase() : g.aproximado ? ", posição aproximada" : ""}">${g.certeza ? losango(g.certeza) : h`<circle r="8"/>`}<text class="nome">${g.nome}</text></a>`)}</g></svg>
    <div class="zoom"><button type="button" aria-label="Aproximar" data-z="1.6">+</button><button type="button" aria-label="Afastar" data-z="0.625">−</button></div>`;
  const xs = P.map(p => p.xy[0]), ys = P.map(p => p.xy[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  let k = Math.min(12, larg * .62 / (x1 - x0 || 1e-6), alt * .62 / (y1 - y0 || 1e-6)), cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  const tela = ([x, y]) => [(x - cx) * k + larg / 2, (y - cy) * k + alt / 2], base = $(".base", el), marcas = $$(".ponto", el), paises = $$(".pais", el), tracos = $$(".linha", el);
  // Ponto longe da costa: afasta até caberem cinco países, senão só aparece água.
  const cabem = () => PAISES.filter(p => { const [x, y] = tela(p.xy); return x > 40 && x < larg - 40 && y > 12 && y < alt - 12; }).length;
  const noMar = ([x, y]) => { const q = $("svg", el).createSVGPoint(); q.x = x; q.y = y; return !$(".terra", el).isPointInFill(q) && !costa.some(c => Math.hypot(c[0] - x, c[1] - y) < 10); };
  P.forEach((p, i) => marcas[i].classList.toggle("mar", noMar(p.xy)));
  if ($(".ponto.mar", el)) while (k > larg / 1000 && cabem() < 5) k *= .9;
  function pinta() {
    base.setAttribute("transform", `translate(${larg / 2} ${alt / 2}) scale(${k}) translate(${-cx} ${-cy})`);
    const ocupado = [], botoes = $(".zoom", el).offsetWidth;
    P.forEach((p, i) => {
      const [x, y] = tela(p.xy), t = $(".nome", marcas[i]);
      marcas[i].setAttribute("transform", `translate(${x} ${y})`);
      t.style.display = ""; t.style.fontSize = "";
      let w = t.getComputedTextLength(); const cabe = larg - 12;
      if (w > cabe) { t.style.fontSize = `${17 * cabe / w}px`; w = cabe; }
      // à direita, à esquerda ou, se nenhum lado comporta o nome, embaixo e puxado para dentro da tela
      const fim = larg - 6 - (botoes && y < 125 ? botoes + 12 : 0), dx = x + 18 + w <= fim ? 18 : x - 18 - w >= 6 ? -18 - w : Math.max(6, Math.min(x - w / 2, larg - 6 - w)) - x, dy = dx === 18 || dx === -18 - w ? 6 : y + 34 < alt ? 30 : -18;
      t.setAttribute("x", dx); t.setAttribute("y", dy);
      const c = [x + dx, y + dy - 16, x + dx + w, y + dy + 4], bate = ocupado.some(o => c[0] < o[2] && c[2] > o[0] && c[1] < o[3] && c[3] > o[1]);
      t.style.display = bate ? "none" : ""; if (!bate) ocupado.push(c);
    });
    PAISES.forEach((p, i) => {
      const [x, y] = tela(p.xy), w = p.nome.length * 4 + 4, c = [x - w, y - 10, x + w, y + 6], some = c[0] < 0 || c[2] > larg || c[1] < 0 || c[3] > alt || ocupado.some(o => c[0] < o[2] && c[2] > o[0] && c[1] < o[3] && c[3] > o[1]);
      paises[i].setAttribute("x", x); paises[i].setAttribute("y", y); paises[i].style.display = some ? "none" : ""; if (!some) ocupado.push(c);
    });
    L.forEach((l, i) => { const pts = l.ids.map(id => onde.get(id)).filter(Boolean).map(tela); tracos[i].setAttribute("d", pts.length > 1 ? "M" + pts.map(p => p.join(" ")).join("L") : ""); });
  }
  const zoom = (f, x = larg / 2, y = alt / 2) => { const n = Math.max(larg / 1000, Math.min(900, k * f)); cx += (x - larg / 2) * (1 / k - 1 / n); cy += (y - alt / 2) * (1 / k - 1 / n); k = n; pinta(); };
  const dedos = new Map(); let andou = 0;
  el.addEventListener("click", e => { const b = e.target.closest("[data-z]"); if (b) zoom(+b.dataset.z); else if (andou > 6) e.preventDefault(); });
  el.addEventListener("wheel", e => { if (!e.ctrlKey && !e.metaKey && !el.matches(":focus-within")) return; e.preventDefault(); const r = el.getBoundingClientRect(); zoom(Math.exp(-e.deltaY / 300), e.clientX - r.left, e.clientY - r.top); }, { passive: false });
  el.addEventListener("pointerdown", e => { if (!dedos.size) andou = 0; dedos.set(e.pointerId, [e.clientX, e.clientY]); });
  el.addEventListener("pointermove", e => {
    const a = dedos.get(e.pointerId); if (!a) return;
    const n = [e.clientX, e.clientY], outro = [...dedos].find(([i]) => i !== e.pointerId)?.[1];
    if (outro) { const r = el.getBoundingClientRect(), d = p => Math.hypot(p[0] - outro[0], p[1] - outro[1]) || 1; zoom(d(n) / d(a), (n[0] + outro[0]) / 2 - r.left, (n[1] + outro[1]) / 2 - r.top); andou = 9; }
    else { andou += Math.hypot(n[0] - a[0], n[1] - a[1]); cx -= (n[0] - a[0]) / k; cy -= (n[1] - a[1]) / k; pinta(); }
    dedos.set(e.pointerId, n);
  });
  for (const t of ["pointerup", "pointercancel", "pointerleave"]) el.addEventListener(t, e => dedos.delete(e.pointerId));
  el.addEventListener("dragstart", e => e.preventDefault());
  pinta();
}

// ---------- árvore ----------
const aberto = new Map(), LN = 200, AN = 172;
let escala = 1;
function arvore(id, P) {
  const foco = R.get(id), nos = [], fios = [], filtrando = ["sobrenome", "geracao", "lugar", "de", "ate", "tipo", "gente"].some(k => P.get(k)), passa = new Set(filtrando ? pessoas(P).map(p => p.id) : []);
  const expandido = (dir, x, prof) => aberto.get(`${id}${dir}${x}`) ?? prof < 2;
  function monta(x, dir, prof, r) {
    const kids = (dir === "s" ? pais(x) : filhos(x)).filter(k => k.p), abre = kids.length && expandido(dir, x, prof) && nos.length < 400;
    const n = { id: x, dir, prof, r, total: kids.length, abre }; nos.push(n);
    n.kids = abre ? kids.map(k => monta(k.p.id, dir, prof + 1, k.r)) : [];
    return n;
  }
  function posiciona(n, cur) { if (!n.kids.length) { n.x = cur.v; cur.v += LN; } else { n.kids.forEach(k => posiciona(k, cur)); n.x = (n.kids[0].x + n.kids.at(-1).x) / 2; } }
  const cima = monta(id, "s", 0), baixo = monta(id, "d", 0);
  for (const raiz of [cima, baixo]) { posiciona(raiz, { v: 0 }); const dx = raiz.x, anda = n => { n.x -= dx; n.y = (n.dir === "s" ? -1 : 1) * n.prof * AN; n.kids.forEach(k => { anda(k); fios.push([n, k]); }); }; anda(raiz); }
  nos.splice(nos.indexOf(baixo), 1);
  const lado = (l, sinal, papel) => l.forEach(({ p, r }, i) => nos.push({ id: p.id, x: sinal * (i + 1) * LN, y: 0, papel, r, solto: true }));
  const ir = irmaos(id), cj = conjuges(id);
  lado(ir.slice(0, 12), -1, "irmão(ã)"); lado(cj, 1, "casal");
  const minX = Math.min(...nos.map(n => n.x)), minY = Math.min(...nos.map(n => n.y)), W = Math.max(...nos.map(n => n.x)) - minX + LN + 60, H = Math.max(...nos.map(n => n.y)) - minY + AN + 60;
  const px = n => n.x - minX + 40, py = n => n.y - minY + 46;
  const duvida = r => r && !FIRME.has(r.nivel);
  const no = n => {
    const p = R.get(n.id), com = n.dir === "d" && n.prof ? conjuges(n.id).map(c => c.p.nome.split(" ")[0]) : [];
    const nota = n.papel || (n.r && n.dir === "s" ? { pai: "pai", mae: "mãe" }[n.r.tipo] : "");
    const botao = (dir, t) => !t ? "" : h`<button type="button" class="${dir === "s" ? "sobe" : "desce"}" data-abre="${id}${dir}${n.id}" aria-expanded="${expandido(dir, n.id, n.prof)}">${expandido(dir, n.id, n.prof) ? "recolher" : dir === "s" ? `+ pais` : `+ ${conta(t, "filho", "filhos")}`}<span class="so-leitor"> de ${p.nome}</span></button>`;
    return h`<div class="no ${n.id === id ? "foco" : ""} ${duvida(n.r) ? "duvida" : ""} ${filtrando && !passa.has(n.id) ? "apagado" : ""}" style="left:${px(n)}px;top:${py(n)}px"><a href="${troca(P, {}, (n.id === id ? "pessoa/" : "arvore/") + n.id)}">${p.nome}<small>${[nota, anos(p)].filter(Boolean).join(", ")}${com.length ? `. Com ${com.join(" e ")}` : ""}${duvida(n.r) ? `. ${NIVEL[n.r.nivel][1]}` : ""}</small></a>
      ${n === cima ? [botao("s", cima.total), botao("d", baixo.total)] : n.dir ? botao(n.dir, n.total) : ""}</div>`;
  };
  const alt = 80, meio = n => px(n) + 88;
  const fio = ([a, b]) => { const [c, d] = a.y < b.y ? [a, b] : [b, a], y1 = py(c) + alt, y2 = py(d), m = (y1 + y2) / 2; return h`<path class="${duvida(b.r) ? "duvida" : ""}" d="M${meio(c)} ${y1}V${m}H${meio(d)}V${y2}"/>`; };
  const fc = nos.find(n => n.id === id && !n.solto), casal = nos.filter(n => n.papel === "casal").at(-1), pai = cima.kids[0], ult = nos.filter(n => n.papel === "irmão(ã)").at(-1);
  const yIrmaos = pai && (py(pai) + alt + py(cima)) / 2;
  return h`<p class="acoes"><a class="botao cheio" href="#/pessoa/${id}">Ler sobre ${foco.nome.split(" ")[0]}</a><a class="botao" href="#/leque/${id}">Ver em leque</a><button type="button" data-escala="1.25">Aproximar</button><button type="button" data-escala="0.8">Afastar</button></p>
    <div class="arvore" tabindex="0" role="group" aria-label="Árvore de ${foco.nome}" data-foco="${meio(fc)} ${py(fc)}"><div class="chao" style="width:${W}px;height:${H}px"><svg width="${W}" height="${H}" aria-hidden="true">
      ${fios.map(fio)}${casal ? h`<path class="casal" d="M${px(fc) + 176} ${py(fc) + 38}H${px(casal)}"/>` : ""}
      ${ult && pai ? h`<path d="M${meio(fc)} ${yIrmaos}H${meio(ult)}"/>${nos.filter(n => n.papel === "irmão(ã)").map(n => h`<path d="M${meio(n)} ${yIrmaos}V${py(n)}"/>`)}` : ""}</svg>${nos.map(no)}</div></div>
    <ul class="legenda"><li><svg aria-hidden="true"><path d="M0 6H40"/></svg>Parentesco com prova ou relato</li><li><svg aria-hidden="true" style="stroke-dasharray:3 6"><path d="M0 6H40"/></svg>Não confirmado: hipótese ou contradição</li><li><svg aria-hidden="true" style="stroke:var(--margem);stroke-width:3"><path d="M0 6H40"/></svg>Casal</li>${ir.length > 12 ? h`<li>Mostrando 12 de ${ir.length} irmãos</li>` : ""}${nos.length >= 400 ? h`<li>Muita gente aberta: recolha um ramo para abrir outro</li>` : ""}</ul>
    <h2 class="so-leitor">Parentes próximos em lista</h2>${parentes(id, "so-leitor")}`;
}
function parentes(id, classe = "") {
  const g = (t, l) => l.length ? h`<div><h3>${t}</h3><ul class="nomes" style="columns:1">${l.map(({ p, r }) => nomeSolto(p, r, r && { pai: t === "Pais" ? "Pai" : "", mae: t === "Pais" ? "Mãe" : "" }[r.tipo]))}</ul></div>` : "";
  const c = [g("Pais", pais(id)), g("Irmãos", irmaos(id).map(({ p }) => ({ p }))), g("Casamentos e uniões", conjuges(id)), g("Filhos", filhos(id))].filter(Boolean);
  return c.length ? h`<div class="lado ${classe}">${c}</div>` : "";
}
function ligaArvore(centra) {
  const a = $(".arvore"); if (!a) return;
  const c = $(".chao", a), [x, y] = a.dataset.foco.split(" ").map(Number);
  c.style.transform = `scale(${escala})`; c.style.margin = `0 ${c.offsetWidth * (escala - 1)}px ${c.offsetHeight * (escala - 1)}px 0`;
  if (centra) { a.scrollLeft = x * escala - a.clientWidth / 2; a.scrollTop = y * escala - a.clientHeight / 2 + 40; }
}

// meio círculo: quem é o centro embaixo, pai sempre à esquerda da mãe, quatro gerações acima
function leque(id) {
  const foco = R.get(id), C0 = 580, RAIOS = [90, 200, 310, 420, 560], setores = [];
  let vagas = [{ id }];
  for (let g = 1; g < RAIOS.length; g++) {
    vagas = vagas.flatMap(v => ["pai", "mae"].map(tipo => {
      const l = v.id ? pais(v.id).filter(x => x.p && x.r.tipo === tipo).sort((a, b) => FIRME.has(b.r.nivel) - FIRME.has(a.r.nivel)) : [];
      return l.length ? { id: l[0].p.id, r: l[0].r, outras: l.length - 1, tipo } : { tipo };
    }));
    vagas.forEach((v, i) => setores.push({ ...v, g, i }));
  }
  const ponto = (r, a) => `${(C0 + r * Math.cos(a)).toFixed(1)} ${(C0 - r * Math.sin(a)).toFixed(1)}`;
  const curto = t => t.length > 18 ? t.slice(0, 17) + "…" : t;
  const setor = ({ id: quem, r, outras, tipo, g, i }) => {
    const w = Math.PI / 2 ** g, a0 = Math.PI - i * w, a1 = a0 - w, [r0, r1] = [RAIOS[g - 1], RAIOS[g]];
    const d = `M${ponto(r1, a0)}A${r1} ${r1} 0 0 1 ${ponto(r1, a1)}L${ponto(r0, a1)}A${r0} ${r0} 0 0 0 ${ponto(r0, a0)}Z`;
    if (!quem) return h`<path class="vago" d="${d}"/>`;
    const p = R.get(quem), meio = a0 - w / 2, graus = meio * 180 / Math.PI, [primeiro, ...resto] = p.nome.split(" ");
    // nas três primeiras voltas o nome acompanha o arco; na última, vai no sentido do raio
    const giro = g < 4 ? 90 - graus : graus > 90 ? 180 - graus : -graus, [x, y] = ponto((r0 + r1) / 2, meio).split(" ");
    const falta = r && !FIRME.has(r.nivel), rotulo = [p.nome, tipo === "pai" ? "pai" : "mãe", anos(p), falta ? NIVEL[r.nivel][1] : "", outras ? "há outra versão" : ""].filter(Boolean).join(", ");
    return h`<a href="#/leque/${quem}" aria-label="${rotulo}"><title>${rotulo}</title><path class="${falta || outras ? "duvida" : ""}" d="${d}"/><text transform="translate(${x} ${y}) rotate(${giro.toFixed(1)})" text-anchor="middle"><tspan x="0" y="-12">${curto(primeiro)}</tspan><tspan x="0" y="6">${curto(resto.join(" "))}</tspan><tspan class="datas" x="0" y="23">${anos(p)}</tspan></text></a>`;
  };
  const achados = setores.filter(s => s.id).length;
  return h`<p class="acoes"><a class="botao cheio" href="#/pessoa/${id}">Ler sobre ${foco.nome.split(" ")[0]}</a><a class="botao" href="#/arvore/${id}">Ver em ramos</a><button type="button" data-escala="1.25">Aproximar</button><button type="button" data-escala="0.8">Afastar</button></p>
    <p class="miudo">${achados} de ${setores.length} lugares preenchidos em quatro gerações. Pai à esquerda, mãe à direita. Contorno tracejado: não confirmado ou com outra versão.</p>
    <div class="arvore" tabindex="0" role="group" aria-label="Antepassados de ${foco.nome} em leque" data-foco="${C0} ${C0}"><div class="chao leque" style="width:1160px;height:690px"><svg width="1160" height="690">${setores.map(setor)}
      <a href="#/pessoa/${id}" aria-label="${foco.nome}"><path class="centro" d="M${C0 - 90} ${C0}A90 90 0 0 1 ${C0 + 90} ${C0}V${C0 + 90}H${C0 - 90}Z"/><text class="centro" x="${C0}" y="${C0}" text-anchor="middle"><tspan x="${C0}" dy="-12">${curto(foco.nome.split(" ")[0])}</tspan><tspan x="${C0}" dy="19">${curto(foco.nome.split(" ").slice(1).join(" "))}</tspan><tspan class="datas" x="${C0}" dy="19">${anos(foco)}</tspan></text></a></svg></div></div>`;
}

// ---------- tempo ----------
const VIDA_MAX = 100;
function vivaEm(p, y) {
  const n = nasc(p), m = morte(p);
  if (p.vivo || (n && y < n) || (m && y > m) || (!n && !m)) return "";
  if (n && m) return "sim";
  return Math.abs(y - (n || m)) <= VIDA_MAX ? "talvez" : "";
}
function vidas(ps, evs, y) {
  const linhas = ps.filter(p => !p.vivo && (nasc(p) || morte(p))).sort((a, b) => (nasc(a) || morte(a) - 50) - (nasc(b) || morte(b) - 50)), cabe = linhas.slice(0, 40);
  if (!cabe.length) return "";
  const todos = [...cabe.flatMap(p => [nasc(p), morte(p)]), ...evs.map(e => ano(e.data))].filter(Boolean), i = Math.floor(Math.min(...todos) / 10) * 10, f = Math.ceil((Math.max(...todos) + 1) / 10) * 10;
  const x = a => (a - i) / (f - i) * 100, passo = [10, 20, 50, 100].find(s => (f - i) / s <= 7) || 200, meus = agrupa(evs, "pessoas");
  return h`<div class="vidas">${Array.from({ length: Math.floor((f - i - 1) / passo) + 1 }, (_, k) => h`<span class="eixo" style="left:${x(i + k * passo)}%">${i + k * passo}</span>`)}${y >= i && y <= f ? h`<span class="hoje" style="left:${x(y)}%"></span>` : ""}
    ${cabe.map(p => { const n = nasc(p), m = morte(p), a = n || Math.max(i, m - 30), b = m || Math.min(f, n + 30), dn = p.nascimento?.data || "", dm = p.morte?.data || "";
      return h`<div class="vida ${y && !vivaEm(p, y) ? "fora" : ""}"><a class="quem" href="#/pessoa/${p.id}">${p.nome}</a> <span class="miudo">${anos(p)}</span><div class="faixa"><span class="barra ${!n || /^[~<>]/.test(dn) ? "ini" : ""} ${!m || /^[~<>]/.test(dm) ? "fim" : ""}" style="left:${x(a)}%;width:${x(b) - x(a)}%"></span>${(meus.get(p.id) || []).filter(e => !["nascimento", "obito"].includes(e.tipo)).map(e => h`<span class="fato" style="left:${x(ano(e.data))}%" title="${ano(e.data)}: ${e.descricao}"></span>`)}</div></div>`; })}</div>
    <p class="miudo">Ponta apagada: data aproximada ou desconhecida. Círculo: acontecimento.${linhas.length > 40 ? ` Mostrando 40 de ${linhas.length} vidas; filtre para ver as outras.` : ""}</p>`;
}

// ---------- páginas ----------
let rota = "", tocando = null;
const lembrar = p => D.para !== "publico" && h`<details class="lembrar"><summary>Contar uma lembrança ou corrigir algo</summary><form data-lembranca="${p.id}"><p>Escreva com as suas palavras. Nada muda nesta página: a mensagem vai para quem cuida do arquivo, e é você quem envia.</p><label>Seu nome<input type="text" name="de" required autocomplete="name"></label><label>O que você lembra, ou o que está errado<textarea name="texto" rows="5" required></textarea></label><p class="miudo">Diga se você viu ou se ouviu contar, e de quem.</p><p class="acoes"><button type="submit">Preparar mensagem</button></p><div hidden><label>Mensagem pronta<textarea name="pronta" rows="8" readonly></textarea></label><p class="miudo" role="status"></p></div></form></details>`;
function envia(f) {
  const v = new FormData(f), p = R.get(f.dataset.lembranca), saida = f.elements.pronta, aviso = $("[role=status]", f);
  saida.value = `Lembrança ou correção para o arquivo "${C.titulo}"\nSobre: ${p.nome} (${p.id})\nDe: ${v.get("de").trim()}\nEscrita em: ${new Date().toLocaleDateString("pt-BR")}\n\n${v.get("texto").trim()}`;
  saida.closest("div").hidden = false; saida.select();
  const manual = () => { aviso.textContent = "Copie o texto acima e mande para quem lhe enviou o Atlas."; };
  if (navigator.share) navigator.share({ text: saida.value }).then(() => { aviso.textContent = "Entregue ao aplicativo que você escolheu."; }, manual);
  else if (navigator.clipboard) navigator.clipboard.writeText(saida.value).then(() => { aviso.textContent = "Copiada. Cole numa conversa com quem lhe enviou o Atlas."; }, manual);
  else manual();
}

const PAGINAS = {
  ""() {
    const capa = R.get(C.capa), foto = capa?.formato === "imagem", ref = R.get(C.partida), anosTodos = D.events.filter(e => e.pessoas?.length).map(e => ano(e.data)), i = Math.min(...anosTodos), f = Math.max(...anosTodos);
    const muitos = (m, n) => [...m].sort((a, b) => b[1].length - a[1].length).slice(0, n), porSob = agrupa(D.people, "sobrenomes"), v = leva("onde");
    const retoma = v && R.get(v.id);
    return [C.titulo, h`<div class="folha"><div class="capa ${foto ? "" : "lisa"}"><div><h1 tabindex="-1">${C.titulo}</h1><p class="sub">${C.subtitulo || "Uma investigação sobre nossas origens, trajetórias e histórias."}</p>
      <p style="margin-top:1.5rem">${C.apresentacao || "Comece por um nome, um lugar, um papel ou um ano. Cada um leva aos outros."}</p>
      <p class="acoes">${retoma ? h`<a class="botao cheio" href="#/historia/${v.id}/${v.n}">Continuar “${retoma.titulo}”</a>` : D.narratives.length ? h`<a class="botao cheio" href="#/historia/${D.narratives[0].id}/1">Conhecer a primeira história</a>` : ""}${ref ? h`<a class="botao" href="#/arvore/${ref.id}">Abrir a árvore</a>` : ""}</p></div>
      ${foto ? h`<figure><a href="#/documento/${capa.id}"><img src="${capa.url}" alt="${altDe(capa)}"></a><figcaption>${capa.titulo}${avisoIA(capa)}</figcaption></figure>` : ""}</div>
      ${secao("Histórias para percorrer", D.narratives.length > 0 && historias())}
      <section><h2>Entrar por</h2><div class="portas">
        ${ref ? h`<div><h3>Uma pessoa</h3><p>${junta([ref, ...conjuges(ref.id).map(c => c.p), ...pais(ref.id).map(c => c.p)].slice(0, 4).map(linkP))}</p></div>` : ""}
        ${porSob.size ? h`<div><h3>Um sobrenome</h3><p>${junta(muitos(porSob, 6).map(([s]) => h`<a href="#/pessoas?sobrenome=${encodeURIComponent(s)}">${s}</a>`))}</p></div>` : ""}
        ${evEm.size ? h`<div><h3>Um lugar</h3><p>${junta(muitos(evEm, 5).map(([l]) => linkL(l)))}</p></div>` : ""}
        ${anosTodos.length ? h`<div><h3>Uma época</h3><p>${junta(C.periodos.filter(p => p.ate >= i && p.de <= f).map(p => h`<a href="#/tempo?de=${p.de}&amp;ate=${p.ate}">${p.nome}</a>`))}</p></div>` : ""}
        ${D.documents.length ? h`<div><h3>Um papel ou uma foto</h3><p>${junta(D.documents.filter(d => d.id !== C.capa).slice(0, 4).map(d => h`<a href="#/documento/${d.id}">${d.titulo}</a>`))}</p></div>` : ""}
        ${D.events.length ? h`<div><h3>Um acontecimento</h3><p>${junta(Object.entries(TIPO).filter(([k]) => k !== "contexto" && D.events.some(e => (e.tipo || "vida") === k)).map(([k, t]) => h`<a href="#/tempo?tipo=${k}">${t}</a>`))}</p></div>` : ""}
      </div>${D.people.length ? "" : h`<p class="aviso">Este arquivo acabou de nascer. Guarde a primeira pessoa ou o primeiro papel e gere o Atlas de novo.</p>`}</section>
      ${secao("O que ainda procuramos", perguntas(D.questions))}</div>`];
  },
  historias: () => ["Histórias", folha("Histórias", "Cada uma se percorre em etapas. Dá para sair no meio e explorar.", h`<section>${D.narratives.length ? historias() : vazio("Ainda não há história aprovada.", pesquisa ? "Rode atlas.py sugerir para ver as que os registros já sustentam." : "")}</section>${secao("Biografias e capítulos", D.bios.length > 0 && h`<ul class="historias">${D.bios.map(b => h`<li><a href="#/texto/${b.id}">${b.titulo}</a> <span class="miudo">${pesquisa ? b.situacao : ""}</span></li>`)}</ul>`)}`)],
  historia(id, P, n) {
    const H = R.get(id); if (!H) return;
    const total = H.etapas.length;
    if (n === "ler") return [H.titulo, folha(H.titulo, H.subtitulo, h`<p class="acoes"><button type="button" data-imprime>Imprimir ou salvar em PDF</button><a class="botao" href="#/historia/${id}/1">Percorrer em etapas</a></p>${H.etapas.map(x => h`<section class="etapa"><p class="voz">${VOZ[x.voz]}</p><h2>${x.titulo}</h2><p style="white-space:pre-line">${x.texto}</p>${soImagem(pega(x.documentos)).filter(d => d.recorte).map(d => peca(d, { aberta: true }))}${papeis(soImagem(pega(x.documentos)).filter(d => !d.recorte))}<div class="miudo">${fontesDe(x)}</div></section>`)}`)];
    n = Math.min(Math.max(+n || 1, 1), total);
    const x = H.etapas[n - 1], evs = pega(x.acontecimentos), docs = pega(x.documentos), imgs = soImagem(docs), L = linhasDe(evs), ids = [x.lugar, ...L.flatMap(l => l.ids)].filter(Boolean), mapa = quadroMapa(ids, L, "Mapa desta etapa", evs), incerto = comVersoes(ids).some(i => R.get(i)?.certeza);
    leva("onde", n < total ? { id, n } : null);
    return [`${H.titulo}, etapa ${n}`, h`<article class="palco"><div class="conto"><p class="miudo">${H.titulo}${H.situacao === "rascunho" ? ". Rascunho, só o pesquisador vê" : ""}</p>
      <div class="surge"><h1 tabindex="-1">${x.titulo}</h1><p class="corpo">${x.texto}</p><p class="voz">${VOZ[x.voz]}${pesquisa && !x.aprovada ? ". Etapa sem aprovação" : ""}</p>
      <div class="miudo">${x.lugar ? h`<p>Lugar: ${linkL(x.lugar, x.lugar_nome, evs[0]?.data)}</p>` : ""}${x.pessoas?.length ? h`<p>Quem: ${junta(pega(x.pessoas).map(linkP))}</p>` : ""}${docs.length ? h`<p>Papéis: ${junta(docs.map(d => h`<a href="#/documento/${d.id}">${d.titulo}</a>`))}</p>` : ""}${pega(x.evidencias).length || x.fontes?.length ? h`<details><summary>De onde vem</summary>${pega(x.evidencias).map(prova)}${x.fontes ? fontesDe({ fontes: x.fontes }) : ""}</details>` : ""}</div></div>
      <div class="passos">${n > 1 ? h`<a class="botao" href="#/historia/${id}/${n - 1}" data-vai="-1">Voltar</a>` : ""}${n < total ? h`<a class="botao cheio" href="#/historia/${id}/${n + 1}" data-vai="1">Avançar</a><button type="button" data-toca aria-pressed="${!!tocando}">${tocando ? "Pausar" : "Avançar sozinho"}</button>` : h`<a class="botao cheio" href="${x.pessoas?.length ? `#/arvore/${x.pessoas.at(-1)}` : "#/historias"}">${x.pessoas?.length ? "Continuar na árvore" : "Outras histórias"}</a>`}<button type="button" data-telao>${document.body.classList.contains("telao") ? "Sair da tela cheia" : "Tela cheia"}</button><a class="fala" href="#/historia/${id}/ler">Ler tudo</a></div>
      <nav aria-label="Etapas"><ol class="trilha">${H.etapas.map((y, i) => h`<li><a href="#/historia/${id}/${i + 1}" ${i + 1 === n ? new Cru('aria-current="step"') : ""} aria-label="Etapa ${i + 1}: ${y.titulo}" title="${y.titulo}">${i + 1}</a></li>`)}</ol></nav></div>
      <div class="vista ${imgs.length && String(mapa) ? "dupla" : ""}">${galeria(imgs)}${mapa}${incerto ? legendaMapa(L, ids) : ""}${!imgs.length && !String(mapa) ? h`<div class="vazio" aria-hidden="true">${evs[0] ? ano(evs[0].data) : "[...]"}</div>` : ""}</div></article>`];
  },
  texto(id) { const b = D.bios.find(x => x.id === id); return b && [b.titulo, folha(b.titulo, "", h`${pesquisa && b.situacao !== "pronto" ? h`<p class="aviso">Texto em ${b.situacao}. Só o pesquisador vê.</p>` : ""}<section class="bio">${new Cru(b.html)}</section>${secao("Nesta história", b.pessoas.length > 0 && h`<ul class="nomes">${pega(b.pessoas).map(p => nomeSolto(p))}</ul>`)}`)]; },
  pessoas(_, P) {
    const ps = pessoas(P).sort((a, b) => a.nome.localeCompare(b.nome, "pt")), s = P.get("sobrenome");
    return ["Pessoas", folha(s ? `Família ${s}` : "Pessoas", conta(ps.length, "pessoa", "pessoas"), h`<form class="filtros" data-filtros><label>Nome, variante ou apelido<input type="search" name="q" value="${P.get("q")}"></label></form>${filtros(P)}<section>${ps.length ? h`<ul class="nomes">${ps.slice(0, 300).map(p => nomeSolto(p))}</ul>${ps.length > 300 ? h`<p class="miudo">Mostrando 300 de ${ps.length}. Busque pelo nome.</p>` : ""}` : vazio("Ninguém com esses filtros.", h`<a href="#/pessoas">Ver todos</a>`)}</section>${ps.length && ps.length < 200 && ps.length < D.people.length ? caminhos(new URLSearchParams({ gente: ps.map(p => p.id).join(",") })) : ""}`)];
  },
  pessoa(id) {
    const p = R.get(id); if (!p) return;
    if (p.vivo) return [p.nome, folha(p.nome, "Pessoa viva", h`<p class="aviso">De quem está vivo, o Atlas mostra só o nome e as ligações.</p>${secao("Família", parentes(id))}<p class="acoes"><a class="botao" href="#/arvore/${id}">Ver na árvore</a></p>`)];
    const evs = evDe.get(id) || [], docs = docDe.get(id) || [], retrato = docs.find(d => d.formato === "imagem" && /retrato/i.test(d.tipo || "")), L = linhasDe(evs, true), onde = evs.flatMap(e => [e.lugar_de, e.lugar]).filter(Boolean);
    const de = t => (D[t] || []).filter(r => r.pessoas?.includes(id)), ger = p.geracao;
    const marca = t => { const e = vida(id, t); return e ? h`${data(e.data)}${e.lugar ? h`, ${linkL(e.lugar, e.lugar_nome)}` : ""} ${nivel(e)}` : ""; };
    return [p.nome, folha(p.nome, [p.profissoes?.join(", "), anos(p)].filter(Boolean).join(". "), h`
      ${retrato ? h`<figure class="retrato"><a href="#/documento/${retrato.id}"><img src="${retrato.url}" alt="${altDe(retrato)}"></a><figcaption>${retrato.titulo}${avisoIA(retrato)}</figcaption></figure>` : ""}
      <p class="acoes"><a class="botao cheio" href="#/arvore/${id}">Ver na árvore</a>${onde.some(ponto) ? h`<a class="botao" href="#/lugares?gente=${id}">Explorar trajetória</a>` : ""}<a class="botao" href="#/tempo?gente=${id}">Ver no tempo</a></p>
      <dl>${[["Nascimento", marca("nascimento")], ["Morte", marca("obito")], ["Também aparece como", [...(p.variantes || []), ...(p.apelidos || [])].join(", ")], ["Geração", ger && h`<a href="#/pessoas?geracao=${ger}">${ger}ª conhecida</a>`]].filter(([, v]) => v && String(esc(v))).map(([a, b]) => h`<dt>${a}</dt><dd>${b}</dd>`)}</dl>
      ${(bioDe.get(id) || []).map(b => h`<section class="bio">${pesquisa && b.situacao !== "pronto" ? h`<p class="aviso">Texto em ${b.situacao}. Só o pesquisador vê.</p>` : ""}<h2>${b.titulo === p.nome ? "A vida" : b.titulo}</h2><div>${new Cru(b.html)}</div></section>`)}
      ${secao("Família", parentes(id))}${secao("Linha do tempo", cronologia(evs, id))}
      ${secao("Trajetória", onde.some(ponto) && h`${quadroMapa(onde, L, `Lugares de ${p.nome}`, evs)}${legendaMapa(L, onde)}`)}
      ${secao("Papéis e fotografias", papeis(docs))}
      ${secao("Histórias em que aparece", D.narratives.some(x => x.etapas.some(y => y.pessoas?.includes(id))) && historias(D.narratives.filter(x => x.etapas.some(y => y.pessoas?.includes(id)))))}
      ${secao("O que não fecha", duvidas(de("conflicts"), de("hypotheses")))}${secao("O que ainda procuramos", perguntas(de("questions")))}
      ${secao("Fontes", fontesDe(evs, docs, D.evidence.filter(e => e.pessoas?.includes(id))))}
      ${secao("Buscas feitas", de("searches").length > 0 && h`<ul class="assentos">${de("searches").map(s => h`<li><span class="ao-lado">${dataTxt(s.data)}</span><p>${s.onde}: ${s.termos.join("; ")}</p><p class="miudo">${s.resultado}${s.achado ? `. ${s.achado}` : ""}${s.limitacoes ? `. Limite: ${s.limitacoes}` : ""}</p></li>`)}</ul>`)}
      ${secao("Notas do pesquisador", p.notas?.length && h`<ul>${p.notas.map(n => h`<li>${n}</li>`)}</ul>`)}${lembrar(p)}`)];
  },
  arvore(id, P) {
    id = R.get(id) ? id : C.partida; const p = R.get(id);
    if (!p) return ["Árvore", folha("Árvore", "", vazio("Ainda não há pessoas neste arquivo.", ""))];
    return [`Árvore de ${p.nome}`, folha(p.nome, "Toque num nome para trazê-lo ao centro.", h`<form class="filtros" data-ir="arvore/"><label>Centrar em<input type="text" name="quem" list="gente" placeholder="Digite um nome" autocomplete="off"></label></form>${filtros(P)}${arvore(id, P)}`)];
  },
  leque(id) {
    id = R.get(id) ? id : C.partida; const p = R.get(id);
    if (!p) return ["Árvore em leque", folha("Árvore em leque", "", vazio("Ainda não há pessoas neste arquivo.", ""))];
    return [`Leque de ${p.nome}`, folha(p.nome, "Toque num antepassado para trazê-lo ao centro.", leque(id))];
  },
  lugares(_, P) {
    const g = lista(P), evs = eventos(P).filter(e => e.tipo !== "contexto" && (e.lugar || e.lugar_de)), um = g.length === 1 && R.get(g[0]), L = linhasDe(evs, !!um), ids = [...new Set(evs.flatMap(e => [e.lugar_de, ...(e.rota || []), e.lugar]).filter(Boolean))], semPonto = ids.filter(i => !ponto(i));
    const grupos = agrupa(pega(ids).map(x => ({ id: x.id, g: x, grupo: [x.pais, x.estado].filter(Boolean).join(", ") || "Sem região anotada" })), "grupo");
    return ["Lugares", folha(um ? h`Trajetória de ${um.nome}` : "Lugares", ids.length ? conta(ids.length, "lugar com registro", "lugares com registro") : "", h`${filtros(P)}${quadroMapa(ids, L, "Mapa dos lugares", evs)}${legendaMapa(L, ids)}<p class="miudo">Arraste para andar e use + e − para aproximar. Círculo vazado: posição aproximada.${semPonto.length ? h` Sem posição no mapa: ${junta(semPonto.map(i => linkL(i)))}.` : ""}</p>
      ${um ? secao("Passo a passo", cronologia(evs, um.id)) : ids.length ? h`<section class="portas">${[...grupos].sort().map(([n, l]) => h`<div><h3>${n}</h3><p>${junta(l.map(x => linkL(x.id)))}</p></div>`)}</section>` : vazio("Nenhum lugar com esses filtros.", "")}`)];
  },
  lugar(id, P) {
    const g = R.get(id); if (!g) return;
    const aqui = D.places.filter(x => naRegiao(x.id, id)).map(x => x.id), evs = D.events.filter(e => [e.lugar, e.lugar_de, ...(e.rota || [])].some(x => aqui.includes(x))), docs = D.documents.filter(d => aqui.includes(d.lugar)), quem = t => [...new Set(evs.filter(e => t.includes(e.tipo) && aqui.includes(e.lugar)).flatMap(e => e.pessoas || []))];
    const pt = ponto(id), todos = [...new Set(evs.flatMap(e => e.pessoas || []))], quando = +P.get("ano") || (evs[0] && ano(evs[0].data)), longe = d => d.data ? Math.abs(ano(d.data) - (quando || ano(d.data))) : 9999, fotos = soImagem(docs).filter(d => /foto/i.test(d.tipo || "")).sort((a, b) => longe(a) - longe(b)), L = linhasDe(evs), nas = quem(["nascimento", "batismo"]);
    const gente = (t, l) => l.length ? h`<div><h3>${t}</h3><ul class="nomes" style="columns:1">${pega(l).map(p => nomeSolto(p))}</ul></div>` : "";
    return [g.nome, folha(g.nome, h`${g.nome_atual && g.nome_atual !== g.nome ? `Hoje, ${g.nome_atual}. ` : ""}${junta([g.municipio !== g.nome && g.municipio, g.estado, g.pais].filter(Boolean).map(r => h`<a href="#/lugares?lugar=${encodeURIComponent("r:" + r)}">${r}</a>`))}`, h`
      <p class="acoes"><a class="botao" href="#/tempo?lugar=${id}">Ver no tempo</a><a class="botao" href="#/pessoas?lugar=${id}">Quem passou por aqui</a>${pt && !g.pais?.includes("inventad") ? h`<a class="botao" target="_blank" rel="noreferrer noopener" href="https://www.openstreetmap.org/?mlat=${pt.lat}&amp;mlon=${pt.lon}#map=11/${pt.lat}/${pt.lon}">Abrir no OpenStreetMap</a>` : ""}</p>
      ${disputa(g)}
      ${fotos.length || g.contexto ? h`<section class="epoca">${galeria(fotos, { completa: true })}${g.contexto ? h`<div><h2>O lugar naquele tempo</h2><p>${g.contexto}</p><div class="miudo">${fontesDe(g)}</div></div>` : ""}</section>` : ""}
      ${secao("Como já se chamou", g.historico?.length && h`<ul class="assentos">${g.historico.map(x => h`<li><span class="ao-lado">${[x.de, x.ate].filter(Boolean).join(" a ")}</span><p>${x.nome}${x.pertencia_a ? `, pertencia a ${x.pertencia_a}` : ""}</p></li>`)}</ul>`)}
      ${pt || comVersoes([id]).some(ponto) ? h`<section>${quadroMapa([id, ...L.flatMap(l => l.ids)], L, `Mapa de ${g.nome}`, evs)}${legendaMapa(L, [id])}</section>` : ""}
      ${secao("Gente daqui", todos.length > 0 && h`<div class="lado">${gente("Nasceram ou foram batizados", nas)}${gente("Casaram", quem(["casamento"]))}${gente("Morreram", quem(["obito"]))}${gente("Viveram ou passaram", todos.filter(x => !nas.includes(x)))}</div>`)}
      ${secao("O que aconteceu", cronologia(evs))}${secao("Papéis e fotografias", papeis(docs))}`)];
  },
  tempo(_, P) {
    const evs = eventos(P), ps = pessoas(P), as = evs.map(e => ano(e.data)), i = Math.min(...as), f = Math.max(...as), y = +P.get("ano") || 0, seculos = unicos(D.events.map(e => Math.ceil(ano(e.data) / 100)));
    const no = y && ps.map(p => [p, vivaEm(p, y)]).filter(([, v]) => v), doAno = y && evs.filter(e => ano(e.data) <= y && (e.ate ? ano(e.ate) : ano(e.data)) >= y), rom = n => ({ 15: "XV", 16: "XVI", 17: "XVII", 18: "XVIII", 19: "XIX", 20: "XX", 21: "XXI" }[n] || n);
    const faixa = (t, a, b) => h`<a href="${troca(P, { de: a, ate: b, ano: "" })}" ${+P.get("de") === a && +P.get("ate") === b ? new Cru('aria-current="true"') : ""}>${t}</a>`;
    if (!D.events.length) return ["Tempo", folha("Tempo", "", vazio("Ainda não há datas neste arquivo.", ""))];
    return ["Tempo", folha(y ? `Em ${y}` : P.get("de") ? `De ${P.get("de")} a ${P.get("ate") || "hoje"}` : "Tempo", (y ? doAno : evs).length ? conta((y ? doAno : evs).filter(e => e.tipo !== "contexto").length, "acontecimento", "acontecimentos") : "", h`
      ${filtros(P)}<p class="fala">Épocas: ${junta(C.periodos.filter(p => p.ate >= ano(D.events[0].data) && p.de <= ano(D.events.at(-1).data)).map(p => faixa(p.nome, p.de, p.ate)))}. Séculos: ${junta(seculos.map(s => faixa(rom(s), s * 100 - 99, s * 100)))}.${y ? h` Década: ${faixa(`${Math.floor(y / 10) * 10}`, Math.floor(y / 10) * 10, Math.floor(y / 10) * 10 + 9)}.` : ""}</p>
      ${evs.length ? h`<form class="ano" data-ano><label for="ano">Quem estava vivo em</label><input id="ano" name="ano" type="range" min="${i}" max="${f}" value="${y || Math.round((i + f) / 2)}"><output for="ano">${y || Math.round((i + f) / 2)}</output><button type="submit">Ver este ano</button>${y ? h`<a href="${troca(P, { ano: "" })}">Ver todos os anos</a>` : ""}</form>` : ""}
      ${y ? h`<section class="lado"><div><h2>Vivos</h2>${no.length ? h`<ul class="nomes" style="columns:1">${no.map(([p, v]) => h`<li>${linkP(p)} <span class="miudo">${nasc(p) ? `${/^[~<>]/.test(p.nascimento?.data || "") ? "cerca de " : ""}${conta(y - nasc(p), "ano", "anos")}` : "idade desconhecida"}${v === "talvez" ? ". Talvez: falta uma das datas" : ""}</span></li>`)}</ul>` : h`<p>Ninguém com data que cubra este ano.</p>`}</div><div><h2>Neste ano</h2>${cronologia(doAno) || h`<p>Nenhum registro deste ano.</p>`}</div></section>` : ""}
      ${vidas(ps, evs, y)}${y ? "" : secao("Ano a ano", cronologia(evs) || vazio("Nada com esses filtros.", h`<a href="#/tempo">Ver tudo</a>`))}`)];
  },
  documentos(_, P) {
    const ok = escolhidas(P), t = P.get("papel"), de = +P.get("de") || -9e9, ate = +P.get("ate") || 9e9, l = P.get("lugar"), solto = !P.get("gente") && !P.get("sobrenome") && !P.get("geracao");
    const ds = D.documents.filter(d => (!t || (d.tipo || "outros") === t) && (solto || pega(d.pessoas).some(ok)) && (!l || (d.lugar && naRegiao(d.lugar, l))) && (!P.get("de") && !P.get("ate") || d.data && ano(d.data) >= de && ano(d.data) <= ate)).sort((a, b) => ordem(a.data || "9999") < ordem(b.data || "9999") ? -1 : 1);
    return ["Documentos", folha("Papéis e fotografias", conta(ds.length, "peça", "peças"), h`${filtros(P, h`<label>Tipo de papel<select name="papel">${opcoes(unicos(D.documents.map(d => d.tipo || "outros")), t, "Todos")}</select></label>`)}<section>${ds.length ? h`${papeis(ds.slice(0, 120))}${ds.length > 120 ? h`<p class="miudo">Mostrando 120 de ${ds.length}. Use os filtros.</p>` : ""}` : vazio(D.documents.length ? "Nada com esses filtros." : pesquisa ? "Ainda não há documentos guardados." : "Nesta versão, os documentos estão reservados.", "")}</section>`)];
  },
  documento(id) {
    const d = R.get(id); if (!d) return;
    const f = R.get(d.fonte), es = D.evidence.filter(e => e.documento === id), evs = D.events.filter(e => pega(e.evidencias).some(x => x.documento === id));
    const tela = d.formato === "imagem" ? h`<div class="tela" tabindex="0" role="group" aria-label="Imagem do documento"><img src="${d.url}" alt="${altDe(d)}"></div><p class="acoes"><button type="button" data-lupa aria-pressed="false">Ampliar para ler</button><a class="botao" href="${d.url}" target="_blank">Abrir a imagem</a></p>` : d.formato === "pdf" ? h`<iframe src="${d.url}" title="${d.titulo}"></iframe><p><a href="${d.url}" target="_blank">Abrir o PDF</a></p>` : d.formato === "texto" ? h`<div class="tela"><p class="leitura" style="padding:1.2rem;border:0">${d.conteudo}</p></div>` : h`<p class="aviso">O navegador não mostra este formato. <a href="${d.url}">Abrir o arquivo</a> no programa do seu computador.</p>`;
    return [d.titulo, folha(d.titulo, dataTxt(d.data) || "Sem data", h`<p>${d.ilustrativa ? h`<span class="selo falso">${ILUSTRATIVA}</span>` : h`<span class="selo">${CLASSE[d.classe] || "Sem classificação"}</span>`}</p>
      ${d.classe === "captura_de_tela" ? h`<p class="aviso">Isto mostra o resultado de uma consulta. Não substitui o documento.</p>` : ""}
      <div class="exame"><div>${tela}</div><div>
        ${d.transcricao ? h`<h2>Transcrição</h2><p class="leitura">${d.transcricao}</p>` : ""}${d.ocr ? h`<h2>Leitura automática (OCR)</h2><p class="miudo">Feita por programa. Pode ter erro.</p><p class="leitura ocr">${d.ocr}</p>` : ""}${d.analise ? h`<h2>Análise</h2><p class="miudo">Interpretação de quem pesquisou, não é o documento.</p><p class="leitura">${d.analise}</p>` : ""}
        <h2>Ficha</h2><dl>${[["Pessoas", d.pessoas?.length && junta(pega(d.pessoas).map(linkP))], ["Lugar", d.lugar && linkL(d.lugar, d.lugar_nome)], ["Tipo", d.tipo], ["Instituição", f?.instituicao], ["Referência", f && fonteTxt(f)], ["Autoria", d.autoria], ["Licença", d.licenca], ["Lido", d.lido && LIDO[d.lido]], ["Observações", d.notas], ["Arquivo", d.arquivo]].filter(([, v]) => v).map(([a, b]) => h`<dt>${a}</dt><dd>${b}</dd>`)}</dl></div></div>
      ${secao("O que este papel sustenta", es.length > 0 && es.map(e => prova(e, id)))}${secao("Acontecimentos ligados", cronologia(evs))}`)];
  },
  acontecimento(id) {
    const e = R.get(id); if (!e) return;
    const docs = pega(pega(e.evidencias).map(x => x.documento)), L = linhasDe([e]), ids = [e.lugar_de, ...(e.rota || []), e.lugar].filter(Boolean), y = ano(e.data), perto = D.events.filter(x => x.id !== id && Math.abs(ano(x.data) - y) <= 3);
    return [e.descricao, folha(e.descricao, h`${data(e.data)}${e.lugar ? h`, ${linkL(e.lugar, e.lugar_nome, e.data)}` : ""}`, h`<p class="acoes">${nivel(e)}</p>${e.notas ? h`<p>${e.notas}</p>` : ""}
      ${secao("Quem estava ali", e.pessoas?.length && h`<ul class="nomes">${pega(e.pessoas).map(p => nomeSolto(p))}</ul>`)}${secao("Como sabemos", pega(e.evidencias).map(prova))}${secao("Papéis", papeis([...new Set(docs)]))}
      ${comVersoes(ids).some(ponto) ? h`<section>${quadroMapa(ids, L, "Onde foi", [e])}${legendaMapa(L, ids)}</section>` : ""}${secao("Por volta dessa época", cronologia(perto))}<p class="acoes"><a class="botao" href="#/tempo?ano=${y}">Ver ${y}</a><a class="botao" href="#/tempo?tipo=${e.tipo || "vida"}">Outros: ${TIPO[e.tipo || "vida"]}</a></p>`)];
  },
  ramos(_, P) {
    const lado = k => { const [id, t] = (P.get(k) || (k === "a" && C.partida ? `${C.partida}:antepassados` : "")).split(":"), p = R.get(id); return p && RAMO[t] ? { p, t, ids: RAMO[t][1](id) } : null; }, a = lado("a"), b = lado("b");
    const form = (k, x) => h`<form class="filtros" data-ramo="${k}"><label>Pessoa<input type="text" name="quem" list="gente" autocomplete="off" value="${x ? `${x.p.nome} (${x.p.id})` : ""}" placeholder="Digite um nome"></label><label>Ramo<select name="tipo">${Object.entries(RAMO).map(([v, [t]]) => h`<option value="${v}" ${x?.t === v ? new Cru("selected") : ""}>${t}</option>`)}</select></label></form>`;
    const ver = x => { if (!x) return ""; const ps = pega([...x.ids]).sort((m, n) => (nasc(m) || 9999) - (nasc(n) || 9999)), Q = new URLSearchParams({ gente: [...x.ids].join(",") }), evs = eventos(Q).filter(e => e.tipo !== "contexto"), as = evs.map(e => ano(e.data)); return h`<p class="miudo">${conta(ps.length, "pessoa", "pessoas")}${as.length ? `, de ${Math.min(...as)} a ${Math.max(...as)}` : ""}. Lugares: ${junta([...new Set(evs.map(e => e.lugar).filter(Boolean))].map(i => linkL(i)))}</p>${caminhos(Q)}<ul class="nomes" style="columns:1">${ps.map(p => nomeSolto(p))}</ul>`; };
    const comum = a && b && [...a.ids].filter(i => b.ids.has(i));
    return ["Ramos", folha("Ramos da família", "Escolha um ramo, ou dois para comparar.", h`${nomesLista}<section class="lado"><div><h2>Um ramo</h2>${form("a", a)}${ver(a)}</div><div><h2>${b ? "Outro ramo" : "Comparar com"}</h2>${form("b", b)}${ver(b)}</div></section>${comum ? secao("Nos dois ramos", comum.length ? h`<ul class="nomes">${pega(comum).map(p => nomeSolto(p))}</ul>` : h`<p>Ninguém em comum.</p>`) : ""}<p class="miudo">Só entram ligações com prova, relato ou dedução. Hipótese fica de fora. Para juntar pessoas à mão, use Filtrar em Pessoas.</p>`)];
  },
  busca(_, P) {
    const q = P.get("q") || "", l = limpo(q), acha = (rs, f) => l ? rs.filter(r => limpo(f(r).filter(Boolean).join(" ")).includes(l)).slice(0, 40) : [], y = /^\d{4}$/.test(q.trim()) && q.trim();
    const ps = acha(D.people, p => [p.nome, ...(p.variantes || []), ...(p.apelidos || [])]), ls = acha(D.places, g => [g.nome, g.nome_atual, ...(g.variantes || []), ...(g.historico || []).map(x => x.nome)]), ds = acha(D.documents, d => [d.titulo, d.tipo, d.transcricao, d.ocr]), es = acha(D.events, e => [e.descricao, e.data]), hs = acha(D.narratives, n => [n.titulo, ...n.etapas.map(x => x.texto)]);
    return [`Busca: ${q}`, folha(h`“${q}”`, "", h`${y ? h`<p class="acoes"><a class="botao cheio" href="#/tempo?ano=${y}">Ver o ano de ${y}</a></p>` : ""}${secao("Pessoas", ps.length > 0 && h`<ul class="nomes">${ps.map(p => nomeSolto(p))}</ul>`)}${secao("Lugares", ls.length > 0 && h`<p>${junta(ls.map(g => linkL(g.id)))}</p>`)}${secao("Histórias", hs.length > 0 && historias(hs))}${secao("Acontecimentos", cronologia(es))}${secao("Papéis e fotografias", papeis(ds))}${[ps, ls, ds, es, hs].every(x => !x.length) ? vazio("Nada encontrado.", "Tente só o primeiro nome, ou outra grafia.") : ""}`)];
  },
  registro(id) {
    const r = R.get(id), pag = { P: "pessoa", D: "documento", T: "acontecimento", G: "lugar", N: "historia" }[id[0]];
    if (r && pag) return PAGINAS[pag](id, new URLSearchParams());
    if (r && id[0] === "E") return [r.afirmacao, folha("Prova", "", h`<section>${prova(r)}</section>${secao("Pessoas", pega(r.pessoas).length > 0 && h`<ul class="nomes">${pega(r.pessoas).map(p => nomeSolto(p))}</ul>`)}`)];
    if (r && id[0] === "F") return [r.titulo, folha(r.titulo, `Fonte ${r.natureza}`, h`<section><p>${fonteTxt(r)}</p></section>${secao("O que ela sustenta", D.evidence.filter(e => e.fonte === id).map(prova))}`)];
    if (r && id[0] === "C") return [r.assunto, folha("O que não fecha", "", h`<section>${duvidas([r], [])}</section>`)];
    return r && [id, folha(r.assunto || r.pergunta || r.texto || r.o_que || r.objetivo || id, "", "")];
  },
};
const VOZ = { documentado: "● O documento diz", relato: "❝ A família conta", contexto: "Contexto da época. Não prova que a família participou", interpretacao: "∴ Interpretação de quem pesquisou", lacuna: "[...] O que não sabemos" };
const historias = (l = D.narratives) => h`<ul class="historias">${l.map(x => h`<li><a href="#/historia/${x.id}/1">${x.titulo}</a>${x.subtitulo ? h`<br>${x.subtitulo}` : ""} <span class="miudo">${conta(x.etapas.length, "etapa", "etapas")}${x.situacao === "rascunho" ? ". Rascunho" : ""}</span></li>`)}</ul>`;
const perguntas = q => { const l = q.filter(x => x.situacao !== "respondida"); return l.length > 0 && h`<ul>${l.map(x => h`<li>${x.pergunta}</li>`)}</ul>`; };
const duvidas = (c, hs) => (c.length || hs.length) > 0 && h`<ul class="assentos">${c.map(x => h`<li><p><strong>${x.assunto}</strong> ${x.situacao === "resolvido" ? "(resolvido)" : ""}</p>${versoesDe(x)}</li>`)}${hs.map(x => h`<li><p><strong>Hipótese ${x.situacao}:</strong> ${x.texto}</p><p class="miudo">A favor: ${(x.a_favor || []).join("; ") || "nada anotado"}. Contra: ${(x.contra || []).join("; ") || "nada anotado"}. O que decide: ${x.teste}</p></li>`)}</ul>`;

// ---------- memória local: onde a pessoa parou ----------
function leva(k, v) { const c = "atlas:" + C.titulo + ":" + k; try { if (v === undefined) return JSON.parse(localStorage.getItem(c)); v ? localStorage.setItem(c, JSON.stringify(v)) : localStorage.removeItem(c); } catch { return null; } }

// ---------- navegação ----------
const MENU = [["historias", "Histórias", /^(historia|texto)/], ["pessoas", "Pessoas", /^pessoa/], ["arvore", "Árvore", /^(arvore|leque)/], ["ramos", "Ramos", /^ramos/], ["lugares", "Lugares", /^lugar/], ["tempo", "Tempo", /^(tempo|acontecimento)/], ["documentos", "Documentos", /^documento/]];
$("#topo").innerHTML = h`<a class="marca" href="#/"><svg width="26" height="32" viewBox="0 0 26 32" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M7 1v30" stroke="var(--margem)"/><path d="M7 7h16M7 16h12"/><path d="M7 25h16" stroke-dasharray="3 3"/></svg>${C.titulo}</a><nav aria-label="Principal">${MENU.map(([r, t]) => h`<a href="#/${r}">${t}</a>`)}</nav><form role="search" data-busca><input type="search" name="q" placeholder="Nome, lugar ou ano" aria-label="Buscar no arquivo"></form>`;
$("#rodape").innerHTML = h`${{ pesquisador: "Versão do pesquisador: mostra rascunhos e registros reservados. Não repasse.", familia: "Versão da família.", publico: "Versão pública." }[D.para]} Gerado em ${dataTxt(D.gerado_em)} pelo Genealogia Aberta. Contorno do mapa: Natural Earth.`;

const ler = () => { const [r, q] = location.hash.replace(/^#\/?/, "").split("?"); let partes; try { partes = r.split("/").map(decodeURIComponent); } catch { partes = ["?"]; } return [r, partes, new URLSearchParams(q)]; };
let anterior = null;
function mostra() {
  const [r, [pag, id, n], P] = ler(), mesma = r === anterior, ativo = mesma && document.activeElement?.name; rota = r;
  const feito = Object.hasOwn(PAGINAS, pag) && PAGINAS[pag](id, P, n), [titulo, corpo] = feito || ["Não encontrado", folha("Não encontrado", "", vazio("Esta página não existe nesta versão do Atlas. O registro pode estar reservado.", h`<a href="#/">Voltar ao começo</a>`))];
  document.title = titulo === C.titulo ? titulo : `${titulo} | ${C.titulo}`;
  if ($("#prova").open) $("#prova").close();
  $("#conteudo").innerHTML = corpo;
  for (const [i, a] of $$("#topo nav a").entries()) MENU[i][2].test(pag) ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current");
  $$(".recorte").forEach(ligaRecorte); $$(".mapa").forEach(ligaMapa); ligaArvore(true);
  if (pag !== "historia" || n === "ler") { para(); document.body.classList.remove("telao"); if (document.fullscreenElement) document.exitFullscreen(); }
  if (!mesma) { if (anterior !== null) { scrollTo(0, 0); $("h1")?.focus({ preventScroll: true }); } } else if (ativo) $(`#conteudo [name="${CSS.escape(ativo)}"]`)?.focus();
  anterior = r;
  if (tocando) agenda();
}
const para = () => { clearTimeout(tocando); tocando = null; };
const agenda = () => { clearTimeout(tocando); const prox = $('[data-vai="1"]'); tocando = prox ? setTimeout(() => { location.hash = prox.hash; }, 6000 + $(".corpo").textContent.length * 60) : null; };
const idDe = t => (t.match(/\((P\d+)\)\s*$/) || [])[1] || (D.people.filter(p => limpo(p.nome) === limpo(t)).length === 1 ? D.people.find(p => limpo(p.nome) === limpo(t)).id : null);

function aplica(f) {
  const v = new FormData(f), [r, , P] = ler();
  if (f.matches("[data-lembranca]")) return envia(f);
  if (f.matches("[data-busca]")) { if (v.get("q").trim()) location.hash = `#/busca?${new URLSearchParams({ q: v.get("q").trim() })}`; return; }
  if (f.matches("[data-ir]")) { const i = idDe(v.get("quem")); if (i) location.hash = troca(P, {}, f.dataset.ir + i); return; }
  if (f.matches("[data-ramo]")) { const i = idDe(v.get("quem")); if (i) location.hash = troca(P, { [f.dataset.ramo]: `${i}:${v.get("tipo")}` }); return; }
  if (f.matches("[data-ano]")) { location.hash = troca(P, { ano: v.get("ano") }); return; }
  const novo = Object.fromEntries(v), mais = novo.mais && idDe(novo.mais); delete novo.mais;
  if (mais) novo.gente = [...new Set([...(novo.gente || "").split(",").filter(Boolean), mais])].join(",");
  location.hash = troca(P, novo, r);
}
addEventListener("submit", e => { e.preventDefault(); aplica(e.target); });
addEventListener("change", e => { const f = e.target.closest("[data-filtros],[data-ir],[data-ramo]"); if (f) aplica(f); });
addEventListener("input", e => { if (e.target.name === "ano") $("output").textContent = e.target.value; });
addEventListener("click", e => {
  const b = e.target.closest("button,a"); if (!b) { if (e.target.id === "prova") e.target.close(); return; }
  const d = b.dataset;
  if (d.prova) abreProva(d.prova);
  else if ("fecha" in d) $("#prova").close();
  else if (d.abre) { const a = $(".arvore"), alvo = d.abre; aberto.set(alvo, b.getAttribute("aria-expanded") !== "true"); mostra(); $(`[data-abre="${alvo}"]`)?.focus({ preventScroll: true }); a.scrollLeft = 0; $(`[data-abre="${alvo}"]`)?.scrollIntoView({ block: "nearest", inline: "center" }); }
  else if (d.escala) { escala = Math.max(.4, Math.min(2, escala * d.escala)); ligaArvore(true); }
  else if ("lupa" in d) { const p = $(".tela").classList.toggle("perto"); b.setAttribute("aria-pressed", p); b.textContent = p ? "Reduzir" : "Ampliar para ler"; }
  else if (d.passa) { const g = b.closest(".galeria"), f = $$("figure", g), n = (+g.dataset.galeria + +d.passa + f.length) % f.length; g.dataset.galeria = n; f.forEach((x, i) => { x.hidden = i !== n; }); $("[aria-live]", g).textContent = `${n + 1} de ${f.length}`; }
  else if ("imprime" in d) print();
  else if ("toca" in d) { tocando ? para() : agenda(); b.setAttribute("aria-pressed", !!tocando); b.textContent = tocando ? "Pausar" : "Avançar sozinho"; }
  else if ("telao" in d) { const liga = document.body.classList.toggle("telao"); (liga ? document.documentElement.requestFullscreen?.() : document.fullscreenElement && document.exitFullscreen())?.catch(() => {}); mostra(); }
});
addEventListener("keydown", e => {
  if (!location.hash.startsWith("#/historia/") || $("#prova").open || e.target.closest("input,select,.mapa") || e.altKey || e.ctrlKey || e.metaKey) return;
  const v = { ArrowRight: 1, PageDown: 1, ArrowLeft: -1, PageUp: -1 }[e.key], a = v && $(`[data-vai="${v}"]`);
  if (a) { e.preventDefault(); location.hash = a.hash; }
  if (e.key === "Escape" && document.body.classList.contains("telao")) { document.body.classList.remove("telao"); mostra(); }
});
document.addEventListener("fullscreenchange", () => { if (!document.fullscreenElement && document.body.classList.contains("telao")) { document.body.classList.remove("telao"); mostra(); } });
let larguraAntes = innerWidth, espera;
addEventListener("resize", () => { if (innerWidth === larguraAntes) return; larguraAntes = innerWidth; clearTimeout(espera); espera = setTimeout(mostra, 200); });
addEventListener("hashchange", mostra);
mostra();
