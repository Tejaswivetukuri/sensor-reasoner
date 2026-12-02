import math

# (average, spread) of each sensor for each activity
rest    = {"hr": (70, 8),   "speed": (0.0, 0.3)}
running = {"hr": (150, 12), "speed": (3.0, 0.6)}

def typicality(x, mean, spread):
    # how typical is the reading x for an activity with this average and spread?
    return math.exp(-0.5 * ((x - mean) / spread) ** 2) / (spread * math.sqrt(2 * math.pi))

def classify(reading):
    # reading is a dict like {"hr": 130, "speed": 2.5}; a missing sensor is simply absent
    score_rest = 1.0
    score_run = 1.0
    for sensor, value in reading.items():
        mean_r, spread_r = rest[sensor]
        mean_u, spread_u = running[sensor]
        score_rest = score_rest * typicality(value, mean_r, spread_r)
        score_run = score_run * typicality(value, mean_u, spread_u)
    total = score_rest + score_run
    return score_rest / total, score_run / total   # chance of Resting, chance of Running

print(classify({"hr": 130, "speed": 2.5}))
print(classify({"hr": 130}))
print(classify({}))
print(classify({"hr": 100}))