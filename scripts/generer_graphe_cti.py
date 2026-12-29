"""Construit un graphe DOT à partir du bundle STIX fictif du portfolio."""
import ipaddress
import json
import shutil
import subprocess
from pathlib import Path
from uuid import UUID

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "examples" / "stix_bundle_enrichi.json"
DOT = ROOT / "graphs" / "graphe_cti_enrichi.dot"
PNG = DOT.with_suffix(".png")


def verify(bundle):
    objects = bundle["objects"]
    by_id = {obj["id"]: obj for obj in objects}
    if len(objects) != len(by_id):
        raise ValueError("Identifiants dupliqués")
    for obj in objects:
        prefix, separator, identifier = obj["id"].partition("--")
        if not separator or prefix != obj["type"] or obj["spec_version"] != "2.1":
            raise ValueError("Identifiant ou version invalide")
        UUID(identifier)
        for key, value in obj.items():
            refs = [value] if key.endswith("_ref") else value if key.endswith("_refs") else []
            if not all(ref in by_id for ref in refs):
                raise ValueError(f"Référence orpheline : {key}")
        if obj["type"] == "ipv4-addr":
            if not any(ipaddress.ip_address(obj["value"]) in ipaddress.ip_network(net)
                       for net in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")):
                raise ValueError("Adresse hors plages de documentation")
        if obj["type"] == "domain-name" and not obj["value"].endswith(".invalid"):
            raise ValueError("Domaine non réservé")
        if obj["type"] == "relationship":
            if obj["relationship_type"] != "based-on" or by_id[obj["source_ref"]]["type"] != "indicator" or by_id[obj["target_ref"]]["type"] != "observed-data":
                raise ValueError("Relation inattendue")
        if obj["type"] == "indicator" and obj["confidence"] != 0:
            raise ValueError("Confiance inattendue pour marqueur fictif")
    print(f"OK : {len(objects)} objets, identifiants uniques et références résolues")
    print("OK : valeurs réseau réservées, relations et confiance vérifiées")
    return by_id


STYLES = {
    "report": ("#DCE9F9", "#4A7BAE", "box", "RAPPORT"),
    "identity": ("#E5EAF1", "#8191A6", "ellipse", "IDENTITÉ"),
    "grouping": ("#DCE9F9", "#4A7BAE", "hexagon", "DOSSIER"),
    "note": ("#FFF0D6", "#D1A04E", "note", "NOTE"),
    "indicator": ("#F9E4EC", "#C16B91", "ellipse", "INDICATEUR"),
    "observed-data": ("#E5E4F9", "#887AC2", "box", "OBSERVATION"),
    "domain-name": ("#DCF1E9", "#6FAE96", "box", "DOMAINE"),
    "ipv4-addr": ("#DCF1E9", "#6FAE96", "box", "IP DOCUMENTATION"),
    "file": ("#DCF1E9", "#6FAE96", "box", "FICHIER"),
}


def quoted(value):
    return json.dumps(value, ensure_ascii=False)


def graph(bundle, by_id):
    nodes = [o for o in bundle["objects"] if o["type"] in STYLES]
    names = {obj["id"]: f"n{i}" for i, obj in enumerate(nodes)}
    groups = {}
    lines = [
        "digraph CTI {",
        'graph [rankdir=TB, bgcolor="#F4F7FB", pad="0.35", nodesep="0.40", ranksep="0.76", splines=polyline, dpi=145, labelloc=t, fontname="DejaVu Sans", label=<<FONT POINT-SIZE="23" COLOR="#172B46"><B>Graphe de renseignement CTI</B></FONT><BR/><FONT POINT-SIZE="12" COLOR="#52657C">Dossier de triage fictif | NOMBRE_OBJETS objets STIX 2.1 | aucune menace réelle établie</FONT>>];',
        'node [fontname="DejaVu Sans", fontsize=11, fontcolor="#172B46", style="filled", margin="0.22,0.12", penwidth=1.5];',
        'edge [fontname="DejaVu Sans Mono", fontsize=9, color="#8295A9", fontcolor="#52657C", arrowsize=0.65, penwidth=1.3];',
    ]
    lines[1] = lines[1].replace("NOMBRE_OBJETS",str(len(bundle["objects"])))
    for o in nodes:
        kind = o["type"]
        fill, color, shape, category = STYLES[kind]
        if kind == "observed-data":
            refs = [by_id[r] for r in o["object_refs"]]
            label = "Relevé " + {"domain-name":"DNS","ipv4-addr":"réseau","file":"fichier"}[refs[0]["type"]]
        elif kind == "note":
            label = o["abstract"] + "\nAucun incident avéré"
        else:
            label = o.get("name", o.get("value", kind))
        if kind == "indicator":
            label += "\nConfiance : 0"
        style = "rounded,filled" if shape == "box" else "filled"
        full_label = quoted(category + "\n" + label)
        lines.append(f'{names[o["id"]]} [shape={shape},style="{style}",color="{color}",fillcolor="{fill}",label={full_label}];')
        groups.setdefault(kind, []).append(names[o["id"]])

    def edge(a, b, label, style="solid"):
        lines.append(f'{names[a]} -> {names[b]} [label={quoted(label)},style={style}];')

    # Selected references: omit repetitive creator references other than report's.
    # Grouping retains full object_refs in JSON, but only indicator edges shown.
    for o in nodes:
        kind = o["type"]
        if kind == "report":
            for ref in o["object_refs"]:
                edge(o["id"], ref, "object_refs")
            edge(o["id"], o["created_by_ref"], "created_by_ref")
        elif kind == "grouping":
            for ref in o["object_refs"]:
                if by_id[ref]["type"] == "indicator":
                    edge(o["id"], ref, "object_refs")
        elif kind == "note":
            for ref in o["object_refs"]:
                edge(o["id"], ref, "object_refs", "dashed")
        elif kind == "observed-data":
            # DNS observation also references the destination IP. The DNS-to-IP
            # resolves_to_refs link is shown below; omit the redundant edge here.
            refs = o["object_refs"][:1] if by_id[o["object_refs"][0]]["type"] == "domain-name" else o["object_refs"]
            for ref in refs:
                edge(o["id"], ref, "object_refs")
        elif kind == "domain-name":
            for ref in o["resolves_to_refs"]:
                edge(o["id"], ref, "resolves_to_refs")
    for o in bundle["objects"]:
        if o["type"] == "relationship":
            edge(o["source_ref"], o["target_ref"], o["relationship_type"])
    for kinds in (("report","identity"),("note","grouping"),("indicator",),("observed-data",),("domain-name","ipv4-addr","file")):
        rank_nodes = [n for k in kinds for n in groups.get(k, [])]
        if kinds[0] == "domain-name":
            # Keep DNS-resolved address underneath the DNS node (not on same row).
            rank_nodes.remove(names[next(o["id"] for o in nodes if o.get("value")=="192.0.2.42")])
        lines.append("{rank=same; " + "; ".join(rank_nodes) + ";}")
    lines.append('}')
    DOT.write_text("\n".join(lines)+"\n", encoding="utf-8")
    print(f"OK : graphe DOT généré ({len(nodes)} nœuds)")


def main():
    bundle=json.loads(BUNDLE.read_text(encoding="utf-8"))
    by_id=verify(bundle)
    graph(bundle,by_id)
    if shutil.which("dot"):
        subprocess.run(["dot","-Tpng",str(DOT),"-o",str(PNG)],check=True)
        print("OK : graphe PNG généré")
    else:
        print("Graphviz absent : source DOT générée, PNG non régénéré.")
    print("Contrôles structurels uniquement ; pas de validation officielle STIX.")


if __name__ == "__main__":
    main()
