def dynamic_route(is_anomaly):
    if is_anomaly:
        return 'Full Network Processing'
    else:
        return 'Early Exit'