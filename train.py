import math
import random
import pickle
import json
import mlflow  # Maps directly to our local custom mlflow.py tracker

# 1. Establish tracking configurations
mlflow.set_tracking_uri("file:///root/model_registry")
mlflow.set_experiment("ECommerce-Threat-Detection")

# 2. Define a pure Python Model Class to replicate the scikit-learn API
class StatisticalAnomalyDetector:
    def __init__(self):
        self.amount_threshold = 0.0
        self.max_allowed_failures = 3

    def fit(self, historical_amounts):
        # Calculate mean manually
        n = len(historical_amounts)
        mean_val = sum(historical_amounts) / n
        
        # Calculate standard deviation manually (Sigma)
        variance = sum((x - mean_val) ** 2 for x in historical_amounts) / n
        std_dev = math.sqrt(variance)
        
        # Establish the upper control bound at 3 Standard Deviations (3-Sigma rule)
        self.amount_threshold = mean_val + (3 * std_dev)
        return mean_val, std_dev

    def predict_single(self, amount, login_failures):
        # Rules engine evaluation: Flags as Anomaly (-1) if it breaks threshold or has high failures
        if amount > self.amount_threshold or login_failures >= self.max_allowed_failures:
            return -1  # Threat Detected
        return 1       # Safe/Normal Transaction

print("\n[1/4] Synthesizing historical transactions via pure Python...")
# Synthesize 1000 normal e-commerce amounts (~$45) and 40 massive threat spikes (~$1500)
historical_data = [random.normalvariate(45.0, 10.0) for _ in range(1000)]
historical_data.extend([random.uniform(1200.0, 2500.0) for _ in range(40)])

with mlflow.start_run():
    print("[2/4] Fitting model and calculating statistical control bounds...")
    model = StatisticalAnomalyDetector()
    mean, sigma = model.fit(historical_data)
    
    # Log parameters to our localized MLOps ledger
    mlflow.log_param("algorithm", "StatisticalZScore")
    mlflow.log_param("calculated_mean", round(mean, 2))
    mlflow.log_param("calculated_sigma", round(sigma, 2))
    mlflow.log_param("computed_threat_threshold", round(model.amount_threshold, 2))
    
    # Evaluate baseline metrics
    outliers = sum(1 for x in historical_data if model.predict_single(x, 0) == -1)
    mlflow.log_metric("baseline_detected_anomalies", outliers)
    
    print(f"Calculated Threat Bound: ${model.amount_threshold:.2f}. Identified {outliers} baseline anomalies.")

    # 3. Serialize and commit the custom model object to disk
    print("[3/4] Serializing custom model object weights...")
    mlflow.sklearn.log_model(
        sk_model=model,
        artifact_path="threat-model",
        registered_model_name="ThreatDetectionModel"
    )

# 4. Promote model to production status
print("[4/4] Promoting model artifact stage to Production...")
client = mlflow.tracking.MlflowClient()
client.transition_model_version_stage(name="ThreatDetectionModel", version=1, stage="Production")

print("\nExecution complete! Custom anomaly engine baseline successfully locked down.")
