import mlflow

mlflow.set_tracking_uri("file:./mlruns")   # 🔥 VERY IMPORTANT

with mlflow.start_run():

    mlflow.log_param("subject", "math")
    mlflow.log_metric("mark", 50)
    mlflow.log_metric("studytime", 5)

    mlflow.log_artifact("machine.py")

    print("Run completed")