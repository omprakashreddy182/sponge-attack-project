def detect_anomaly(latency, threshold=0.5):
    if latency > threshold:
        return True
    return False