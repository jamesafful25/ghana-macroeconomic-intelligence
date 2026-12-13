
from app.connectors.imf import fetch_imf_indicator_data

# Fetch Ghana GDP growth
gdp_growth = fetch_imf_indicator_data("NGDP_RPCH")

print("IMF GDP Growth Data:")
print(gdp_growth)

# Fetch Ghana inflation
inflation = fetch_imf_indicator_data("PCPIPCH")

print("\nIMF Inflation Data:")
print(inflation)
