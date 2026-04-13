def aggregate(data):
    result = {}

    for r in data:
        cat = r["category"]

        if cat not in result:
            result[cat] = 0

        result[cat] += r["amount"]

    return result
