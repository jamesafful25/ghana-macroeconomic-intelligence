

from app.connectors.imf_weo_metadata import fetch_imf_weo_metadata


metadata_records = fetch_imf_weo_metadata("Ghana")

print("\nIMF WEO METADATA")
print("=" * 80)

for record in metadata_records:
    print(
        f"Code: {record['series_code']} | "
        f"Original: {record['original_series_code']} | "
        f"Latest actual year: {record['latest_actual_year']} | "
        f"Release: {record['dataset_release']}"
    )

print("\nTotal metadata records:", len(metadata_records))
