from pathlib import Path
from typing import Any
from pyshacl import validate
from rdflib import Graph, Namespace

LOG = Namespace("http://neurozeljko.org/ontologies/cross-border-logistics#")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")


def load_combined_graph(
    ontology_path: Path = Path("ontology/08-cross-border-logistics-trade.ttl"),
    extension_path: Path = Path("ontology/logistics-enterprise-extension.ttl"),
    taxonomy_path: Path = Path("taxonomy/logistics-skos-taxonomy.ttl"),
    dataset_path: Path = Path("data/enterprise-cross-border-dataset.ttl"),
) -> Graph:
    graph = Graph()
    graph.parse(ontology_path, format="turtle")
    if extension_path.exists():
        graph.parse(extension_path, format="turtle")
    graph.parse(taxonomy_path, format="turtle")
    if dataset_path.exists():
        graph.parse(dataset_path, format="turtle")
    return graph


def extract_clean_subgraph(full_graph: Graph) -> Graph:
    """Filters out negative SHACL test records to isolate production-ready triples."""
    clean = Graph()
    for prefix, ns in full_graph.namespaces():
        clean.bind(prefix, ns)

    invalid_nodes = {
        LOG.Shipment_INVALID_999,
        LOG.Leg_INVALID_Dates,
        LOG.Decl_INVALID_Currency,
        LOG.Cargo_INVALID_WeightAndTemp,
    }
    for s, p, o in full_graph:
        if s in invalid_nodes or o in invalid_nodes:
            continue
        clean.add((s, p, o))
    return clean


def run_shacl_gatekeeper(
    data_graph: Graph,
    shacl_path: Path = Path("shacl/logistics-validation-shapes.ttl"),
) -> tuple[bool, str]:
    shacl_graph = Graph()
    shacl_graph.parse(shacl_path, format="turtle")
    conforms, _, report_text = validate(
        data_graph=data_graph,
        shacl_graph=shacl_graph,
        inference="rdfs",
        abort_on_first=False,
    )
    return bool(conforms), str(report_text)


def export_shipment_jsonld(
    data_graph: Graph,
    output_path: Path = Path("data/verified-shipments.jsonld"),
) -> str:
    construct_query = """
    PREFIX log:  <http://neurozeljko.org/ontologies/cross-border-logistics#>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
    CONSTRUCT {
        ?shipment a log:Shipment ;
                  log:shipmentId ?shipmentId ;
                  log:originCountryCode ?origin ;
                  log:destinationCountryCode ?destination ;
                  log:hasCustomsDeclaration ?decl ;
                  log:containsCargoItem ?cargo .
        ?decl log:mrnNumber ?mrn ;
              log:declaredValue ?declaredValue ;
              log:currencyCode ?currency .
        ?cargo log:hasCargoCategory ?category ;
               log:taricCode ?taric .
        ?category skos:prefLabel ?catLabelEn ;
                  skos:exactMatch ?euCode .
    }
    WHERE {
        ?shipment a log:Shipment ;
                  log:shipmentId ?shipmentId ;
                  log:originCountryCode ?origin ;
                  log:destinationCountryCode ?destination ;
                  log:hasCustomsDeclaration ?decl ;
                  log:containsCargoItem ?cargo .
        ?decl log:mrnNumber ?mrn ;
          log:declaredValue ?declaredValue ;
          log:currencyCode ?currency .
        ?cargo log:hasCargoCategory ?category .
        OPTIONAL { ?cargo log:taricCode ?taric . }
        ?category skos:prefLabel ?catLabelEn .
        FILTER(LANG(?catLabelEn) = "en")
        OPTIONAL { ?category skos:exactMatch ?euCode . }
    }
    """
    result_graph = data_graph.query(construct_query).graph
    jsonld_str = result_graph.serialize(format="json-ld", indent=2)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(jsonld_str, encoding="utf-8")
    return jsonld_str


def query_crosswalk_by_legacy_code(data_graph: Graph, legacy_code: str) -> dict[str, Any]:
    sparql = f"""
    PREFIX log:  <http://neurozeljko.org/ontologies/cross-border-logistics#>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
    SELECT ?concept ?prefEn ?prefSr ?prefHu ?prefDe ?prefNl ?prefFr ?exactMatch
    WHERE {{
        ?concept a skos:Concept ;
                 log:legacyErpCode ?code ;
                 skos:prefLabel ?prefEn .
        FILTER(STR(?code) = "{legacy_code}" && LANG(?prefEn) = "en")
        OPTIONAL {{ ?concept skos:prefLabel ?prefSr . FILTER(LANG(?prefSr) = "sr") }}
        OPTIONAL {{ ?concept skos:prefLabel ?prefHu . FILTER(LANG(?prefHu) = "hu") }}
        OPTIONAL {{ ?concept skos:prefLabel ?prefDe . FILTER(LANG(?prefDe) = "de") }}
        OPTIONAL {{ ?concept skos:prefLabel ?prefNl . FILTER(LANG(?prefNl) = "nl") }}
        OPTIONAL {{ ?concept skos:prefLabel ?prefFr . FILTER(LANG(?prefFr) = "fr") }}
        OPTIONAL {{ ?concept skos:exactMatch ?exactMatch . }}
    }}
    """
    rows = list(data_graph.query(sparql))
    if not rows:
        return {}
    row = rows[0]
    return {
        "concept": str(row.concept),
        "en": str(row.prefEn),
        "sr": str(row.prefSr) if row.prefSr else None,
        "hu": str(row.prefHu) if row.prefHu else None,
        "de": str(row.prefDe) if row.prefDe else None,
        "nl": str(row.prefNl) if row.prefNl else None,
        "fr": str(row.prefFr) if row.prefFr else None,
        "exactMatch": str(row.exactMatch) if row.exactMatch else None,
    }


def get_business_roi_kpis(data_graph: Graph) -> dict[str, Any]:
    client_sparql = """
    PREFIX log: <http://neurozeljko.org/ontologies/cross-border-logistics#>
    SELECT (COUNT(DISTINCT ?client) AS ?activeClients)
           (AVG(?legacyHrs) AS ?avgLegacyHours)
           (AVG(?newHrs) AS ?avgSemanticHours)
           (SUM(?gmv) AS ?totalQuarterlyGmv)
    WHERE {
        ?client a log:TradeClient ;
                log:legacyOnboardingHours ?legacyHrs ;
                log:onboardingHours ?newHrs ;
                log:quarterlyGmvEur ?gmv .
    }
    """
    c_row = list(data_graph.query(client_sparql))[0]
    legacy_avg = float(c_row.avgLegacyHours)
    semantic_avg = float(c_row.avgSemanticHours)
    reduction_pct = round(((legacy_avg - semantic_avg) / legacy_avg) * 100.0, 2)

    detention_sparql = """
    PREFIX log: <http://neurozeljko.org/ontologies/cross-border-logistics#>
    SELECT (COUNT(DISTINCT ?shipment) AS ?shipmentCount)
           (SUM(?saved) AS ?totalAvoidedDetention)
    WHERE {
        ?shipment a log:Shipment ;
                  log:hasCustomsDeclaration ?decl .
        ?decl log:avoidedDetentionCostEur ?saved .
    }
    """
    d_row = list(data_graph.query(detention_sparql))[0]
    return {
        "active_b2b_clients": int(c_row.activeClients),
        "avg_legacy_onboarding_hours": round(legacy_avg, 2),
        "avg_semantic_onboarding_hours": round(semantic_avg, 2),
        "onboarding_time_reduction_pct": reduction_pct,
        "quarterly_cross_border_gmv_eur": round(float(c_row.totalQuarterlyGmv), 2),
        "verified_shipments": int(d_row.shipmentCount),
        "avoided_detention_penalties_eur": round(float(d_row.totalAvoidedDetention), 2),
    }


if __name__ == "__main__":
    full = load_combined_graph()
    clean = extract_clean_subgraph(full)
    ok_clean, report_clean = run_shacl_gatekeeper(clean)
    ok_full, _ = run_shacl_gatekeeper(full)
    print(f"Total triples in combined graph: {len(full)}")
    print(f"Clean enterprise graph conforms: {ok_clean}")
    if not ok_clean:
        print(report_clean)
    print(f"Full graph (with invalid test records) conforms: {ok_full}")
    export_shipment_jsonld(clean)
    print("Business ROI KPIs:", get_business_roi_kpis(clean))
