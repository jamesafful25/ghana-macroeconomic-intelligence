
from app.connectors.imf import fetch_imf_indicator_data


# Additional IMF indicators to investigate
additional_indicators = {
    "PPPGDP": "GDP at purchasing power parity",
    "PPPPC": "GDP per capita at purchasing power parity",
    "PPPSH": "GDP share of world",
    "PPPEX": "PPP conversion rate",
    "BCA": "Current account balance",
    "BCA_NGDPD": "Current account balance as percentage of GDP",
    "GGXCNL_NGDP": "Government net lending or borrowing",
    "GGXWDG_NGDP": "Government gross debt"
}


print("\nIMF ADDITIONAL INDICATOR TEST")
print("=" * 60)

for indicator_code, indicator_name in additional_indicators.items():

    try:
        observations = fetch_imf_indicator_data(
            indicator_code,
            "GHA"
        )

        if observations:
            years = [
                observation["year"]
                for observation in observations
            ]

            latest_observation = max(
                observations,
                key=lambda observation: observation["year"]
            )

            print(f"\nIndicator: {indicator_name}")
            print(f"Code: {indicator_code}")
            print(f"Available observations: {len(observations)}")
            print(f"First year: {min(years)}")
            print(f"Latest year: {latest_observation['year']}")
            print(f"Latest value: {latest_observation['value']}")

        else:
            print(f"\nIndicator: {indicator_name}")
            print(f"Code: {indicator_code}")
            print("No observations returned.")

    except Exception as error:
        print(f"\nIndicator: {indicator_name}")
        print(f"Code: {indicator_code}")
        print(f"Error: {error}")

print("\n" + "=" * 60)
print("IMF INDICATOR TEST COMPLETED")
