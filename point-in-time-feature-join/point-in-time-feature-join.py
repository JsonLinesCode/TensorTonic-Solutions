def point_in_time_join(events: list, feature_rows: list, ttl: int) -> list:
    """
    Returns one dictionary per event with the feature value that was known at that time.
    """
    out = []
    for event in events:
        newest_timestamp = None
        new_event = event
        new_event["value"] = None
        for feature in feature_rows:
            if (feature["entity_id"] == event["entity_id"] and feature["timestamp"] <= event["timestamp"] and event["timestamp"]-feature["timestamp"] <= ttl):
                if newest_timestamp:
                    if (newest_timestamp < feature["timestamp"]):
                        newest_timestamp = feature["timestamp"]
                        new_event["value"] = feature["value"]
                else:      
                    new_event["value"] = feature["value"]
        out.append(new_event)
    return out
