def normalize(data):
    data["client"] = data.get("client", "").strip().title()
    
    try:
        data["total"] = round(float(data.get("total", "0")), 2)
    except ValueError:
        data["total"] = 0.0  

    return data
