# -*- coding: utf-8 -*-
"""Base de 12 meses de todos os FIIs, Fiagros e FI-Infra negociados na B3 e das ações do IDIV. Grava mercado.json, lido pela guia Minha carteira.
Só usa a biblioteca padrão. Roda nos dias úteis pelo GitHub (.github/workflows/atualiza.yml) ou à mão: python3 ativos.py [--max 80] [--sem-listados]

  preços       COTAHIST da B3 (arquivo do dia; se faltarem muitos dias ou o ativo for novo, o arquivo do ano), fechamento sem ajuste
  proventos    página de empresas e fundos listados da B3, consultada só quando a cota passa a ser negociada "ex" ou quando a última consulta está velha
  IFIX e IDIV  B3; Selic (11) e IPCA (433), Banco Central

mercado.json: datas; ativos {código: n nome, c tipo (F FII, G Fiagro, I FI-Infra, A ação), i posição do primeiro pregão, p fechamento em centavos
(o primeiro valor e depois só a diferença de um pregão para o outro), u último dia com negócio se não for o último pregão,
d proventos [data com, tipo, valor por cota, pagamento] (R rendimento, D dividendo, J juros sobre capital, A amortização), s desdobramentos [data com, fator],
q dia da última consulta de proventos, x 1 se há uma variação de preço que nenhum evento explica}. Valores de proventos e preços anteriores a um desdobramento ficam na base antiga."""
import base64, datetime as dt, io, json, pathlib, sys, time, urllib.error, urllib.request, zipfile

aqui = pathlib.Path(__file__).parent
ARQ = pathlib.Path(next((a for a in sys.argv[1:] if a.endswith(".json")), aqui / "mercado.json"))
MAX = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 80
LISTADOS, COTACOES = "https://sistemaswebb3-listados.b3.com.br/", "https://bvmf.bmfbovespa.com.br/InstDados/SerHist/COTAHIST_"
JANELA, PAUSA, RECUSAS = 400, 3, 8  # dias corridos guardados; segundos entre consultas; recusas seguidas da B3 que encerram as consultas do dia
hoje = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).date()
iso, num = lambda s: f"{s[6:10]}-{s[3:5]}-{s[:2]}", lambda s: float(s.replace(".", "").replace(",", "."))
diz = lambda *a: print(*a, flush=True)
recusas = RECUSAS if "--sem-listados" in sys.argv else 0  # com --sem-listados, nada é pedido à página de listados: proventos, IFIX, IDIV e listas ficam como estão


def baixa(url, tenta=3, espera=20):
    for k in range(tenta):
        try:
            with urllib.request.urlopen(url, timeout=300) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            erro = e
        except Exception as e: erro = e
        if k < tenta - 1: time.sleep(espera * (k + 1))
    raise RuntimeError(f"{url[:90]}: {erro}")


def b3(rota, o):
    """Uma consulta à página de listados. Se a B3 recusar, devolve None e o ativo fica para outra vez."""
    global recusas
    if recusas >= RECUSAS: return None
    time.sleep(PAUSA)
    try:
        r = json.loads(baixa(LISTADOS + rota + base64.b64encode(json.dumps(o, separators=(",", ":")).encode()).decode(), 1)); recusas = 0; return r
    except Exception as e:
        recusas += 1; diz("recusada:", rota.split("/")[-2], o.get("identifierFund") or o.get("issuingCompany") or o.get("index") or o.get("typeFund"), str(e)[-40:]); time.sleep(PAUSA * 3); return None


def linhas(nome):
    """Negócios do mercado à vista em um arquivo COTAHIST: código, dia, tipo de papel (BDI), nome, especificação, preço, ISIN."""
    z = baixa(f"{COTACOES}{nome}.ZIP")
    if z is None: return []
    with zipfile.ZipFile(io.BytesIO(z)) as a, a.open(a.namelist()[0]) as h:
        return [(l[12:24].strip(), f"{l[2:6]}-{l[6:8]}-{l[8:10]}", l[10:12], l[27:39].strip(), l[39:49], int(l[108:121]) / int(l[210:217]), l[230:242].strip())
                for l in io.TextIOWrapper(h, "latin-1") if l[:2] == "01" and l[24:27] == "010"]


def le():
    """mercado.json com os preços de volta à forma {dia: centavos}."""
    if not ARQ.exists(): return {"datas": [], "ativos": {}, "listas": {}, "marcas": {}}
    M = json.loads(ARQ.read_text(encoding="utf-8"))
    for a in M["ativos"].values():
        c, px = 0, {}; a.setdefault("s", [])
        for d, x in zip(M["datas"][a["i"]:], a["p"]): c += x; px[d] = c
        a["px"] = px
    return M


def tipo(t, bdi, esp, L):
    """Letra do tipo de ativo, ou None se ele não entra na base."""
    if t in L["idiv"]: return "A"
    if not esp.startswith("CI") or not t.endswith("11"): return None
    return "F" if bdi == "12" else "G" if t[:4] in L["fiagro"] else "I" if t[:4] in L["infra"] else None


def listas(L):
    """Fiagros, FI-Infra e carteira do IDIV, relidos uma vez por semana. FIIs saem do próprio arquivo de cotações."""
    if L.get("dia", "") > str(hoje - dt.timedelta(7)): return L
    novo = {}
    for k, f in (("fiagro", "FIAGRO"), ("infra", "FI-INFRA")):
        r = b3("fundsListedProxy/Search/GetListFunds/", {"language": "pt-br", "typeFund": f, "pageNumber": 1, "pageSize": 100, "keyword": ""})
        if r and r["results"]: novo[k] = sorted({x["acronym"] for x in r["results"]} | set(L.get(k, [])))
    r = b3("indexProxy/indexCall/GetPortfolioDay/", {"language": "pt-br", "pageNumber": 1, "pageSize": 200, "index": "IDIV", "segment": "1"})
    if r and r["results"]: novo["idiv"] = sorted(x["cod"] for x in r["results"])
    if len(novo) == 3: novo["dia"] = str(hoje)
    return {"fiagro": [], "infra": [], "idiv": [], **L, **novo}


def precos(M):
    """Acrescenta os pregões que faltam. Devolve o histórico de quem é novo na base, se for preciso."""
    A, L = M["ativos"], M["listas"]; ult = M["datas"][-1] if M["datas"] else ""
    falta = [d for k in range(10, -1, -1) if (d := hoje - dt.timedelta(k)).weekday() < 5 and str(d) > ult]
    corte = str(hoje - dt.timedelta(JANELA)); novos = [t for t in L["idiv"] if t not in A]
    if not ult or ult < str(hoje - dt.timedelta(10)) or novos: vem = [x for a in range(int(corte[:4]), hoje.year + 1) for x in linhas(f"A{a}")]
    else: vem = [x for d in falta for x in linhas(f"D{d:%d%m%Y}")]
    vem.sort(key=lambda x: x[1]); marcas = M.setdefault("marcas", {})
    for t, d, bdi, nome, esp, p, i in vem:
        if d < corte: continue
        c = tipo(t, bdi, esp, L) or (A[t]["c"] if t in A else None)
        if not c: continue
        a = A.setdefault(t, {"n": nome, "c": c, "px": {}, "d": [], "s": []}); a.update(n=nome, c=c); a["px"][d] = round(p); a["isin"] = i
        m = esp[4:8].strip(); ant = a.get("m", "")
        if m.startswith("E") and m != ant and a["px"].keys() - {d}: marcas.setdefault(t, []).append([d, m])  # primeiro dia "ex"
        a["m"] = m
    # troca de código: o mesmo ISIN, negociado antes com outro código, continua a mesma série
    por = {}
    for t, a in A.items(): por.setdefault(a.get("isin"), []).append(t)
    for i, ts in por.items():
        t, *velhos = sorted(ts, key=lambda t: max(A[t]["px"]), reverse=True); a = A[t]
        for v in velhos if i else []:
            b = A.pop(v); marcas.pop(v, None); a["px"] = {**b["px"], **a["px"]}; a["de"] = v
            a["d"], a["s"] = a["d"] or b["d"], a["s"] or b["s"]; diz("troca de código:", v, "->", t)
        por[i] = t
    ini = {t: min(a["px"]) for t, a in A.items()}
    for t, d, _, _, _, p, i in vem:
        if t not in A and corte <= d < ini.get(por.get(i), ""): A[por[i]]["px"][d] = round(p); A[por[i]]["de"] = t
    dias = {}
    for a in A.values():
        for d in a["px"]: dias[d] = dias.get(d, 0) + 1
    M["datas"] = sorted(d for d in dias if d >= corte)
    for t in [t for t, a in A.items() if not any(d >= corte for d in a["px"])]: del A[t]
    M["marcas"] = {t: v for t, l in marcas.items() if t in A and (v := [x for x in l if x[0] >= corte])}


TIPOS = {"RENDIMENTO": "R", "DIVIDENDO": "D", "JRS CAP PROPRIO": "J"}


def proventos(t, a):
    if a["c"] == "A": r = b3("listedCompaniesProxy/CompanyCall/GetListedSupplementCompany/", {"issuingCompany": t[:4], "language": "pt-br"})
    else: r = b3("fundsProxy/fundsCall/GetListedSupplementFunds/", {"cnpj": "0", "identifierFund": t[:4], "typeFund": 7})
    if not r: return False
    r = r[0] if isinstance(r, list) else r; corte = str(hoje - dt.timedelta(JANELA)); novos = {}
    for c in r.get("cashDividends") or []:
        if c["isinCode"] != a["isin"] or iso(c["lastDatePrior"]) < corte: continue
        k = (iso(c["lastDatePrior"]), TIPOS.get(c["label"].strip(), "A"), iso(c["paymentDate"]) if c["paymentDate"] else "")
        novos[k] = round(novos.get(k, 0) + num(c["rate"]), 8)
    ini = min((k[0] for k in novos), default="9")
    a["d"] = sorted([x for x in a["d"] if corte <= x[0] < ini] + [[k[0], k[1], v, k[2]] for k, v in novos.items() if v])
    for s in r.get("stockDividends") or []:
        x = iso(s["lastDatePrior"])
        if s["isinCode"] != a["isin"] or x < corte: continue
        f, l = num(s["factor"]), s["label"].strip()
        f = 1 + f / 100 if l in ("DESDOBRAMENTO", "BONIFICACAO") else f if l == "GRUPAMENTO" else None
        if f and [x, round(f, 8)] not in a["s"]: a["s"] = sorted(a["s"] + [[x, round(f, 8)]])
    a["q"] = str(hoje); return True


def consulta(M):
    """Fila de consultas do dia: quem ficou ex sem provento correspondente, quem nunca foi consultado e quem foi consultado há mais tempo."""
    A, D = M["ativos"], M["datas"]; ex = lambda c: next((d for d in D if d > c), None)
    def ordem(t):
        a = A[t]; q = a.get("q", ""); tem = {ex(x[0]) for x in a["d"] + a["s"]}
        return (0 if not q else 1 if any(d not in tem and d >= q for d, _ in M["marcas"].get(t, [])) else 2, q, t)
    if recusas >= RECUSAS: diz("proventos: consultas desligadas;", sum("q" not in a for a in A.values()), "ativos ainda sem nenhuma consulta"); return
    fila = [t for t in sorted(A, key=ordem) if ordem(t)[0] < 2 or A[t]["q"] <= str(hoje - dt.timedelta(25))][:MAX]; ok = 0
    for t in fila:
        ok += proventos(t, A[t])
        if recusas >= RECUSAS: diz("A B3 está recusando as consultas; o resto fica para a próxima vez."); break
    diz("proventos:", ok, "de", len(fila), "ativos na fila;", sum("q" not in a for a in A.values()), "ainda sem nenhuma consulta")


def confere(M):
    """Marca os ativos com um salto de preço que nenhum evento explica, e lista as datas ex sem provento."""
    D = M["datas"]; sem = 0
    for t, a in M["ativos"].items():
        fator = {next((d for d in D if d > c), None): f for c, f in a["s"]}; div = {}
        for c, _, v, _p in a["d"]: e = next((d for d in D if d > c), None); div[e] = div.get(e, 0) + v
        k = sorted(a["px"]); a.pop("x", None)
        for x, y in zip(k, k[1:]):
            r = (a["px"][y] / 100 + div.get(y, 0)) * fator.get(y, 1) / (a["px"][x] / 100)
            if not .6 < r < 1.6: a["x"] = 1; diz("salto sem explicação:", t, y, a["px"][x] / 100, "->", a["px"][y] / 100, f"({r:.2f})")
        if a.get("q"): sem += sum(d not in div and d not in fator and "S" not in m for d, m in M["marcas"].get(t, []))
    diz("datas ex sem provento registrado:", sem, "de", sum(map(len, M["marcas"].values())))


def indices(M):
    for k in ("IFIX", "IDIV"):
        v = dict(M.get(k.lower(), []))
        for ano in range(int(M["datas"][0][:4]) if not v else (hoje - dt.timedelta(20)).year, hoje.year + 1):
            r = b3("indexStatisticsProxy/IndexCall/GetPortfolioDay/", {"index": k, "language": "pt-br", "year": str(ano)})
            for l in (r or {}).get("results", []):
                for m in range(1, 13):
                    if l.get(f"rateValue{m}"): v[f'{ano}-{m:02d}-{l["day"]:02d}'] = num(l[f"rateValue{m}"])
        M[k.lower()] = sorted([d, x] for d, x in v.items() if d >= M["datas"][0])
    a = dt.date.fromisoformat(M["datas"][0])
    for k, s, ini in (("selic", 11, a), ("ipca", 433, a - dt.timedelta(120))):
        try: M[k] = [[iso(x["data"]), float(x["valor"])] for x in json.loads(baixa(f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{s}/dados?formato=json&dataInicial={ini:%d/%m/%Y}&dataFinal={hoje:%d/%m/%Y}"))]
        except Exception as e: diz("Banco Central:", k, e)


def grava(M):
    D = M["datas"]; A = {}
    for t in sorted(M["ativos"]):
        a = M["ativos"][t]; px = {d: p for d, p in a["px"].items() if d >= D[0]}; i = D.index(min(px)); p, ant, u = [], 0, max(px)
        for d in D[i:]: v = px.get(d, ant); p.append(v - ant); ant = v
        A[t] = {"n": a["n"], "c": a["c"], "i": i, "p": p, "d": [x for x in a["d"] if x[0] >= D[0]], **({"s": s} if (s := [x for x in a["s"] if x[0] >= D[0]]) else {}), **({"u": u} if u != D[-1] else {}), **{k: a[k] for k in ("q", "x", "de", "isin", "m") if a.get(k)}}
    j = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    cab = {"gerado": f"{dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%MZ}", **{k: M[k] for k in ("datas", "ifix", "idiv", "selic", "ipca", "listas", "marcas")}}
    ARQ.write_text("{" + ",\n".join(f"{j(k)}:{j(v)}" for k, v in cab.items()) + ',\n"ativos":{\n' + ",\n".join(f"{j(t)}:{j(a)}" for t, a in A.items()) + "\n}}\n", encoding="utf-8")
    diz(ARQ.name, ARQ.stat().st_size, "bytes;", len(A), "ativos;", D[0], "a", D[-1])


def main():
    M = le(); antes = M["datas"][-1:]; M["listas"] = listas(M["listas"]); assert M["listas"]["idiv"], "a B3 não informou a carteira do IDIV"
    precos(M)
    if M["datas"][-1:] == antes and "--sempre" not in sys.argv: diz("sem pregão novo desde", *antes)
    indices(M); consulta(M); confere(M); grava(M)


if __name__ == "__main__": main()
