from pathlib import Path
from src.validate_logistics_kg import (
    export_shipment_jsonld,
    extract_clean_subgraph,
    get_business_roi_kpis,
    load_combined_graph,
    query_crosswalk_by_legacy_code,
    run_shacl_gatekeeper,
)


def test_cq1_clean_enterprise_dataset_passes_all_shacl_shapes() -> None:
    full_graph = load_combined_graph()
    clean_graph = extract_clean_subgraph(full_graph)
    conforms, report = run_shacl_gatekeeper(clean_graph)
    assert conforms, f"Expected valid enterprise dataset to conform, got:\n{report}"


def test_cq2_malformed_shipments_and_cargo_blocked_by_shacl() -> None:
    full_graph = load_combined_graph()
    conforms, report = run_shacl_gatekeeper(full_graph)
    assert not conforms
    assert "ISO 3166-1 alpha-2" in report
    assert "ISO 4217" in report
    assert "estimatedArrival must be greater than or equal to estimatedDeparture" in report
    assert "grossWeightKg must be greater than or equal to netWeightKg" in report
    assert "temperatureMaxCelsius must be greater than or equal to temperatureMinCelsius" in report


def test_cq3_six_language_skos_and_sap_erp_crosswalk() -> None:
    full_graph = load_combined_graph()
    dairy = query_crosswalk_by_legacy_code(full_graph, "MATKL_DAIRY01")
    assert dairy["en"] == "Chilled Dairy Products"
    assert dairy["sr"] == "Rashlađeni mlečni proizvodi"
    assert dairy["hu"] == "Hűtött tejtermékek"
    assert dairy["de"] == "Gekühlte Milchprodukte"
    assert dairy["nl"] == "Gekoelde zuivelproducten"
    assert dairy["fr"] == "Produits laitiers réfrigérés"
    assert dairy["exactMatch"] == "http://data.europa.eu/qw1/prodcom2024/105111"

    auto = query_crosswalk_by_legacy_code(full_graph, "MATKL_WIRE01")
    assert auto["en"] == "Automotive Wiring Harnesses"
    assert auto["nl"] == "Kabelbomen voor motorvoertuigen"
    assert auto["fr"] == "Faisceaux de câbles automobiles"
    assert auto["exactMatch"] == "http://data.europa.eu/qw1/prodcom2024/293110"


def test_cq4_client_acquisition_and_onboarding_roi_metrics() -> None:
    full_graph = load_combined_graph()
    clean_graph = extract_clean_subgraph(full_graph)
    kpis = get_business_roi_kpis(clean_graph)
    assert kpis["active_b2b_clients"] == 8
    assert kpis["avg_semantic_onboarding_hours"] == 3.25
    assert kpis["onboarding_time_reduction_pct"] > 97.0
    assert kpis["quarterly_cross_border_gmv_eur"] == 4385000.0
    assert kpis["verified_shipments"] == 8
    assert kpis["avoided_detention_penalties_eur"] == 10980.0


def test_cq5_jsonld_export_contains_all_eight_verified_shipments(tmp_path: Path) -> None:
    full_graph = load_combined_graph()
    clean_graph = extract_clean_subgraph(full_graph)
    out_file = tmp_path / "verified-shipments.jsonld"
    jsonld_output = export_shipment_jsonld(clean_graph, out_file)
    assert out_file.exists()
    for idx in range(1, 9):
        assert f"SHP-2026-00{idx}" in jsonld_output
