
from app.connectors.fred import fetch_fred_series_observations


observations = fetch_fred_series_observations(
    series_id="DFF",
    observation_start="2025-01-01"
)

print("FRED SERIES: DFF")
print("Total observations:", len(observations))

print("\nFirst observation:")
print(observations[0])

print("\nLatest observation:")
print(observations[-1])
