
from collections import Counter

from app.connectors.statsgh import fetch_all_statsgh_observations


# STEP 1: Retrieve and transform all four datasets.
observations = fetch_all_statsgh_observations()


# STEP 2: Count observations by indicator.
indicator_counts = Counter(
    observation["indicator_code"]
    for observation in observations
)


# STEP 3: Display the results.
print("\nSTATSGH CONNECTOR TEST")
print("----------------------")

print("Total transformed observations:", len(observations))

print("\nObservations by indicator:")

for code, count in sorted(indicator_counts.items()):
    print(f"{code}: {count}")


# STEP 4: Display one transformed record.
if observations:
    print("\nSAMPLE TRANSFORMED OBSERVATION:")
    print(observations[0])
