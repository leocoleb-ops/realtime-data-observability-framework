import os
import json
import pickle
import time

# Simulate the MLflow Run context manager pattern
class MockRun:
    def __enter__(self): return self
    def __exit__(self, exc_type, exc_val, exc_tb): pass

def set_tracking_uri(uri): print(f"[Offline MLOps] Connected to local disk registry at: {uri}")
def set_experiment(name): print(f"[Offline MLOps] Initialized Experiment Hub: {name}")
def start_run(): return MockRun()
def log_param(key, value): print(f"[Tracking Metrics] Parameter Captured -> {key}: {value}")
def log_metric(key, value): print(f"[Tracking Metrics] Performance Metric -> {key}: {value}")

# Simulate the mlflow.sklearn model serialization submodule
class SklearnMock:
    def log_model(self, sk_model, artifact_path, registered_model_name):
        registry_dir = f"/root/model_registry/{registered_model_name}"
        os.makedirs(registry_dir, exist_ok=True)
        
        # Serialize and dump model binary weights to a localized file
        model_file_path = f"{registry_dir}/version_1.pkl"
        with open(model_file_path, "wb") as f:
            pickle.dump(sk_model, f)
        
        # Create the registry ledger entry
        metadata = {
            "model_name": registered_model_name,
            "version": 1,
            "stage": "None",
            "binary_path": model_file_path,
            "last_updated": time.strftime('%Y-%m-%d %H:%M:%S')
        }
        with open(f"{registry_dir}/metadata.json", "w") as f:
            json.dump(metadata, f, indent=4)
            
        print(f"[Model Registry] Successfully committed '{registered_model_name}' v1 binary to storage.")

# Simulate the mlflow.tracking.MlflowClient metadata state engine
class TrackingMock:
    class MlflowClient:
        def __init__(self, tracking_uri=None): pass
        def transition_model_version_stage(self, name, version, stage):
            meta_path = f"/root/model_registry/{name}/metadata.json"
            if os.path.exists(meta_path):
                with open(meta_path, "r") as f:
                    meta = json.load(f)
                meta["stage"] = stage
                with open(meta_path, "w") as f:
                    json.dump(meta, f, indent=4)
                print(f"[Model Registry State] Target '{name}' v{version} successfully promoted to Stage: [{stage}]")
            else:
                print(f"[Error] Target model '{name}' not found in registry.")

# Bind internal properties to match MLflow namespace expectations
sklearn = SklearnMock()
tracking = TrackingMock()
