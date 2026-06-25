import json
import time
import sys
import requests

TARGET_OM_IP = "172.16.240.5"
BASE_URL = f"http://{TARGET_OM_IP}:8585/api/v1"

print("\n=======================================================")
print("  OPENMETADATA RESILIENT LINEAGE FABRICATOR")
print("=======================================================\n")

print("--> Please paste your ingestion-bot JWT Token:")
JWT_TOKEN = input().strip()

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {JWT_TOKEN}"
}

session = requests.Session()
session.headers.update(headers)

# 1. Fetching Component Identifiers
print("[1/3] Querying system registry for active asset keys...")
try:
    # Table lookup
    req_t = session.get(f"{BASE_URL}/tables/name/SparkService.analytics_db.default_schema.user_activities_stream", timeout=10)
    t_id = req_t.json().get("id")
    
    # Pipeline lookup
    req_p = session.get(f"{BASE_URL}/pipelines/name/SparkJobsEngine.RealTimeUserActivityMonitoring", timeout=10)
    p_id = req_p.json().get("id")
    
    # ML Model lookup
    req_m = session.get(f"{BASE_URL}/mlmodels/name/MlflowModelRegistry.ThreeSigmaThreatDetector", timeout=10)
    m_id = req_m.json().get("id")
    
    if not all([t_id, p_id, m_id]):
        print("✘ Failed to isolate target asset IDs from registry.")
        sys.exit(1)
        
    print(f"  ✔ Isolated Table UUID:    {t_id}")
    print(f"  ✔ Isolated Pipeline UUID: {p_id}")
    print(f"  ✔ Isolated ML Model UUID:  {m_id}")

except Exception as e:
    print(f"  ✘ Connection failed during registry discovery: {e}")
    sys.exit(1)

# 2. Sequential Graph Edge Stitching
print("\n[2/3] Knitting visual structural lineage edge pathways...")

edges = [
    {
        "label": "Table ➔ Pipeline",
        "payload": {"edge": {"fromEntity": {"id": t_id, "type": "table"}, "toEntity": {"id": p_id, "type": "pipeline"}}}
    },
    {
        "label": "Pipeline ➔ ML Model",
        "payload": {"edge": {"fromEntity": {"id": p_id, "type": "pipeline"}, "toEntity": {"id": m_id, "type": "mlmodel"}}}
    }
]

for edge in edges:
    print(f"--> Provisioning relationship dependency link: [{edge['label']}]")
    try:
        req_edge = session.put(f"{BASE_URL}/lineage", json=edge["payload"], timeout=20)
        
        if req_edge.status_code in [200, 201]:
            print(f"  ✔ [{edge['label']}] Successfully registered and committed.")
        else:
            print(f"  ✕ Server rejected edge link (Status {req_edge.status_code}): {req_edge.text}")
            
    except Exception as e:
        print(f"  ✘ Network transaction failed for node edge link: {e}")
    
    # Give the backend search index engine 3 seconds to clear its lock before pushing the next node
    print("    [Cooldown] Pacing pipeline execution to avoid search cluster concurrency locks...")
    time.sleep(3)

print("\n=======================================================")
print("✔ [PROCESS COMPLETE] METADATA SEEDING SEQUENCE FINISHED")
print("=======================================================\n")
print("Open your web browser control panel, navigate to the table asset,")
print("and verify the active directional lineage layout canvas.")
