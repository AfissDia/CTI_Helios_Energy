"""Contrôles structurels et cas de test sur les données fictives du portfolio."""
import csv
import json
from pathlib import Path
from uuid import UUID

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(name):
    return json.loads((EXAMPLES / name).read_text(encoding="utf-8"))


def check_stix_id(identifier, expected_type):
    prefix, separator, value = identifier.partition("--")
    check(separator and prefix == expected_type, f"Identifiant STIX invalide : {identifier}")
    UUID(value)


def main():
    with (EXAMPLES / "indicateurs.csv").open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    check(len(rows) == 2, "Nombre de lignes inattendu")
    values = {row["valeur"] for row in rows}
    check(values == {"review.invalid", "192.0.2.42"}, "Valeur hors jeu fictif")
    print("OK : jeu CSV fictif")

    event = read_json("misp_event.json")["Event"]
    check({a["value"] for a in event["Attribute"]} == values, "Attributs MISP incohérents")
    check(event["distribution"] == "0" and not event["published"], "Diffusion MISP inattendue")
    check(all(a["to_ids"] is False for a in event["Attribute"]), "Attribut actif en détection")
    print("OK : cohérence MISP et CSV")

    bundle = read_json("stix_bundle.json")
    check(bundle["type"] == "bundle", "Type bundle inattendu")
    check_stix_id(bundle["id"], "bundle")
    objects = bundle["objects"]
    ids = {obj["id"] for obj in objects}
    check(len(ids) == len(objects), "Identifiant STIX dupliqué")
    for obj in objects:
        check_stix_id(obj["id"], obj["type"])
        check(obj["spec_version"] == "2.1", "Version STIX inattendue")
        refs = obj.get("object_refs", []) + ([obj["created_by_ref"]] if "created_by_ref" in obj else [])
        check(all(ref in ids for ref in refs), "Référence STIX orpheline")
    indicator = next(obj for obj in objects if obj["type"] == "indicator")
    check(indicator["pattern"] == "[domain-name:value = 'review.invalid']", "Pattern inattendu")
    print("OK : structure et références STIX")

    cases = json.loads((ROOT / "tests" / "events.json").read_text(encoding="utf-8"))
    # Reproduction explicite de la sélection simple du fichier Sigma.
    # Ce test n'exécute pas de moteur Sigma ni de SIEM.
    for index, case in enumerate(cases, 1):
        event = case["event"]
        result = event.get("event_type") == "review_requested" and event.get("environment") == "training"
        check(result == case["expected"], f"Cas de test {index} en échec")
    print(f"OK : {len(cases)}/{len(cases)} cas de sélection")
    print("Tous les contrôles locaux ont réussi.")


if __name__ == "__main__":
    main()
