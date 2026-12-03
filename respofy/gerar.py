#!/usr/bin/env python3
"""Gera respofy/index.html (versão de leitura do Respofy) a partir de um dump do ArtifactData.

Uso:  python3 gerar.py <pasta_dump> [saida.html]
<pasta_dump>/<colecao>/<doc_id>.json  (formato do ArtifactData out_dir; arquivos que começam com "." são ignorados)
Coleções usadas: avaliacoes, respostas, mencoes, funcionarios, reputacao.
Nada de avatares, sugestoes, rodadas, rascunhos, textos de resposta ou nomes completos sai no arquivo.
"""
import json, os, sys, datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
CAMPOS = {
    "avaliacoes": ["casa", "autor", "estrelas", "data_aprox", "hora_aprox", "plataforma", "respondida", "temas", "texto", "titulo"],
    "respostas": ["casa", "status", "critica", "estrelas", "plataforma"],
}

def ler(pasta, col):
    p = os.path.join(pasta, col)
    out = []
    if not os.path.isdir(p):
        return out
    for f in sorted(os.listdir(p)):
        if f.startswith(".") or not f.endswith(".json"):
            continue
        try:
            d = json.load(open(os.path.join(p, f), encoding="utf-8"))
        except Exception:
            continue
        out.append({"id": f[:-5], "data": d})
    return out

def limpar(pasta):
    D = {}
    for col, campos in CAMPOS.items():
        D[col] = [{"id": x["id"], "data": {k: x["data"][k] for k in campos if k in x["data"]}} for x in ler(pasta, col)]
    men = []
    for x in ler(pasta, "mencoes"):
        d = {k: v for k, v in x["data"].items() if k != "a_confirmar"}
        d["itens"] = [{k: v for k, v in i.items() if k != "a_confirmar"} for i in d.get("itens", [])]
        men.append({"id": x["id"], "data": d})
    D["mencoes"] = men
    D["funcionarios"] = [{"id": x["id"], "data": {"casa": x["data"].get("casa"),
        "funcionarios": [{"nome": f.get("nome"), "funcao": f.get("funcao")} for f in x["data"].get("funcionarios", [])]}}
        for x in ler(pasta, "funcionarios")]
    D["reputacao"] = sorted(ler(pasta, "reputacao"), key=lambda x: x["id"])[-2:]
    D["avatares"] = []; D["sugestoes"] = []; D["rodadas"] = []
    return D

def main():
    pasta = sys.argv[1]
    saida = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, "index.html")
    D = limpar(pasta)
    agora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))
    quando = agora.strftime("%d/%m/%Y às %Hh%M")
    t = open(os.path.join(AQUI, "template.html"), encoding="utf-8").read()
    js = json.dumps(D, ensure_ascii=False).replace("</", "<\\/")
    html = t.replace("__DADOS__", js, 1).replace("__QUANDO__", quando, 1)
    open(saida, "w", encoding="utf-8").write(html)
    print(saida, len(html), {k: len(v) for k, v in D.items()})

if __name__ == "__main__":
    main()
