def validate(data):
    errors = []
    if not data.get("client"):
        errors.append("Client introuvable")
    if not data.get("date"):
        errors.append("Date introuvable")
    if not data.get("facture"):
        errors.append("Numéro de facture introuvable")
    if data.get("total", 0) == 0:
        errors.append("Montant total invalide ou manquant")
    return {"valid": len(errors) == 0, "errors": errors}
