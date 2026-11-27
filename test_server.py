"""
AeroSathi 8-Module & Judging Criteria Automated Test Suite
Verifies:
1. Live Air Intelligence Dashboard (CPCB NAQI piecewise interpolation, Station attribution)
2. AeroSathi AI Orchestrator with RAG Knowledge Base & Tool Calling
3. Smart Daily Routine Planner (Morning-to-night personalized schedules)
4. Indoor Air Guardian (Corsi-Rosenthal CADR, Multimodal Image Inspector)
5. EcoChoice Recommendation Engine (Transit, household alternatives)
6. Impact Calculator (CO2, vehicle-km, cigarette equivalents)
7. Community Air Network (Challenges, Leaderboard, Crowdsourced radar & civic drafter)
8. Household Profile & Settings
"""

import os
os.environ["NO_PROXY"] = "localhost,127.0.0.1"

import urllib.request
proxy_handler = urllib.request.ProxyHandler({})
opener = urllib.request.build_opener(proxy_handler)
urllib.request.install_opener(opener)

import json
import time
import sys

BASE_URL = "http://127.0.0.1:8080"

def run_tests():
    print("=================================================================")
    print(" AeroSathi 8-Module & Judging Parameters Automated Test Suite")
    print("=================================================================")
    
    passed = 0
    failed = 0

    def test(name, func):
        nonlocal passed, failed
        try:
            func()
            print(f" [PASS] {name}")
            passed += 1
        except Exception as e:
            print(f" [FAIL] {name}: {e}")
            failed += 1

    # MODULE 1: Live Air Intelligence Dashboard & CPCB Methodology
    print("\n--- Module 01: Live Air Intelligence & CPCB Methodology ---")
    def test_cpcb_aqi_and_station():
        req = urllib.request.urlopen(f"{BASE_URL}/api/aqi?city=Delhi-NCR")
        assert req.status == 200
        data = json.loads(req.read().decode('utf-8'))
        assert "station" in data and "operator" in data
        assert "cpcb_aqi" in data
        assert data["cpcb_aqi"]["aqi_available"] is True
        assert data["cpcb_aqi"]["methodology"].startswith("CPCB")
        assert "sub_indices" in data["cpcb_aqi"]
        assert "pm25" in data["cpcb_aqi"]["sub_indices"]
        assert "data_source_badge" in data
        assert len(data["hourly_forecast"]) == 24
    test("01.1: CPCB NAQI piecewise interpolation & station attribution", test_cpcb_aqi_and_station)

    # MODULE 2: AeroSathi AI Assistant with RAG & Function Calling
    print("\n--- Module 02: AeroSathi AI Assistant (RAG & Tools) ---")
    def test_rag_search():
        payload = json.dumps({"query": "n95 mask mohfw health advisory"}).encode('utf-8')
        req = urllib.request.Request(f"{BASE_URL}/api/rag-search", data=payload, headers={'Content-Type': 'application/json'})
        resp = urllib.request.urlopen(req)
        assert resp.status == 200
        data = json.loads(resp.read().decode('utf-8'))
        assert "results" in data and len(data["results"]) > 0
        assert "MoHFW" in data["results"][0]["title"] or "Advisory" in data["results"][0]["title"]
    test("02.1: RAG Knowledge base semantic search", test_rag_search)

    def test_ai_orchestrator():
        payload = json.dumps({
            "message": "Why should my asthmatic child avoid morning walks during winter smog?",
            "city": "Delhi-NCR"
        }).encode('utf-8')
        req = urllib.request.Request(f"{BASE_URL}/api/ai-orchestrator", data=payload, headers={'Content-Type': 'application/json'})
        resp = urllib.request.urlopen(req)
        assert resp.status == 200
        data = json.loads(resp.read().decode('utf-8'))
        assert "evidence" in data
        assert "rag_citations" in data["evidence"]
        assert "impact_explanation" in data
        assert len(data["recommendations"]) > 0
    test("02.2: AI Orchestrator with evidence citations and impact explanation", test_ai_orchestrator)

    # MODULE 3: Smart Daily Routine Planner
    print("\n--- Module 03: Smart Daily Routine Planner ---")
    def test_routine_planner():
        payload = json.dumps({
            "city": "Delhi-NCR",
            "profile": "family_with_infant",
            "housing": "apartment_mid_floor",
            "commute": "metro_and_walk"
        }).encode('utf-8')
        req = urllib.request.Request(f"{BASE_URL}/api/routine", data=payload, headers={'Content-Type': 'application/json'})
        resp = urllib.request.urlopen(req)
        data = json.loads(resp.read().decode('utf-8'))
        assert len(data["schedule"]) >= 5
        assert "Golden Window" in data["schedule"][2]["phase"] or "Solar" in data["schedule"][2]["phase"]
    test("03.1: Diurnal inversion-synchronized daily schedule generation", test_routine_planner)

    # MODULE 4: Indoor Air Guardian & Multimodal Inspector
    print("\n--- Module 04: Indoor Air Guardian & Multimodal Inspector ---")
    def test_cadr_diy_calculator():
        payload = json.dumps({
            "length_m": 4.5, "width_m": 4.0, "height_m": 2.8,
            "fan_type": "box_fan_20in", "num_filters": 4, "filter_grade": "merv13"
        }).encode('utf-8')
        req = urllib.request.Request(f"{BASE_URL}/api/cadr-calculator", data=payload, headers={'Content-Type': 'application/json'})
        resp = urllib.request.urlopen(req)
        data = json.loads(resp.read().decode('utf-8'))
        assert data["cadr_cfm"] >= 400
        assert data["ach"] >= 10.0
        assert data["savings_percentage"] >= 65
    test("04.1: Corsi-Rosenthal CADR / ACH & cost savings calculation", test_cadr_diy_calculator)

    def test_multimodal_image_inspector():
        payload = json.dumps({
            "image_category": "air_filter",
            "notes": "Filter has dark grey soot on pleats"
        }).encode('utf-8')
        req = urllib.request.Request(f"{BASE_URL}/api/analyze-image", data=payload, headers={'Content-Type': 'application/json'})
        resp = urllib.request.urlopen(req)
        assert resp.status == 200
        data = json.loads(resp.read().decode('utf-8'))
        assert "health_score" in data
        assert "findings" in data and len(data["findings"]) > 0
        assert "recommendations" in data and len(data["recommendations"]) > 0
    test("04.2: Multimodal AI filter & room inspection diagnostics", test_multimodal_image_inspector)

    # MODULE 5: EcoChoice Recommendation Engine
    print("\n--- Module 05: EcoChoice Recommendation Engine ---")
    def test_eco_choices():
        payload = json.dumps({"city": "Delhi-NCR"}).encode('utf-8')
        req = urllib.request.Request(f"{BASE_URL}/api/eco-choices", data=payload, headers={'Content-Type': 'application/json'})
        resp = urllib.request.urlopen(req)
        assert resp.status == 200
        data = json.loads(resp.read().decode('utf-8'))
        assert "transit_recommendations" in data
        assert "household_practices" in data
        assert len(data["transit_recommendations"]) >= 3
    test("05.1: EcoChoice public transit & clean household recommendations", test_eco_choices)

    # MODULE 6: Impact Calculator
    print("\n--- Module 06: Impact Calculator ---")
    def test_impact_calculator():
        payload = json.dumps({
            "days": 30, "family_size": 4, "aqi": 388,
            "actions": ["diy_air_purifier", "n95_transit", "carpool_transit", "electric_heater_switch"]
        }).encode('utf-8')
        req = urllib.request.Request(f"{BASE_URL}/api/impact-simulate", data=payload, headers={'Content-Type': 'application/json'})
        resp = urllib.request.urlopen(req)
        data = json.loads(resp.read().decode('utf-8'))
        assert data["cigarettes_equivalent_saved_per_person"] > 0
        assert data["community_co2_prevented_kg"] > 0
        assert data["vehicle_km_saved"] > 0
    test("06.1: Berkeley Earth cigarette, CO2, and vehicle-km impact simulation", test_impact_calculator)

    # MODULE 7: Community Air Network
    print("\n--- Module 07: Community Air Network ---")
    def test_community_network():
        req_c = urllib.request.urlopen(f"{BASE_URL}/api/challenges")
        assert req_c.status == 200
        data_c = json.loads(req_c.read().decode('utf-8'))
        assert len(data_c["challenges"]) >= 3

        req_l = urllib.request.urlopen(f"{BASE_URL}/api/leaderboard")
        assert req_l.status == 200
        data_l = json.loads(req_l.read().decode('utf-8'))
        assert len(data_l["leaderboard"]) >= 3
    test("07.1: Clean-air community challenges & neighborhood leaderboard", test_community_network)

    # MODULE 8: Profile & Settings
    print("\n--- Module 08: Profile & Settings ---")
    def test_profile_persistence():
        payload = json.dumps({
            "location": "Delhi-NCR",
            "family_size": 5,
            "has_children": True,
            "has_seniors": True,
            "commute_mode": "metro_and_walk"
        }).encode('utf-8')
        req = urllib.request.Request(f"{BASE_URL}/api/profile", data=payload, headers={'Content-Type': 'application/json'})
        resp = urllib.request.urlopen(req)
        assert resp.status == 200
        data = json.loads(resp.read().decode('utf-8'))
        assert data["success"] is True
        assert data["profile"]["family_size"] == 5
    test("08.1: Household profile settings persistence", test_profile_persistence)

    print("\n=================================================================")
    print(f" Summary: {passed} Passed, {failed} Failed across all 8 Modules")
    print("=================================================================")
    return failed == 0

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
