import json
import random

precision = round(random.uniform(0, 250), 2)

result = {
    "max_precision": precis,
    "limit": 2
}

with open("result.json", "w") as f:
    json.dump(result, f, indent=4)

print(result)
