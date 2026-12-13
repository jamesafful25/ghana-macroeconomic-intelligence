

from pathlib import Path

from openpyxl import load_workbook


# ---------------------------------------------------------
# 1. Locate the downloaded IMF WEO workbook
# ---------------------------------------------------------

BACKEND_DIR = Path(__file__).resolve().parents[2]

WEO_WORKBOOK_PATH = (
    BACKEND_DIR / "data" / "reference" / "WEOOct2026all.xlsx"
)


# ---------------------------------------------------------
# 2. Retrieve and extract IMF WEO metadata
# ---------------------------------------------------------

def fetch_imf_weo_metadata(country_name="Ghana"):
    """
    Extract IMF WEO series metadata for a country.

    This function reads metadata only.
    It does not retrieve or save economic observations.
    """

    # Confirm that the workbook exists.
    if not WEO_WORKBOOK_PATH.exists():
        raise FileNotFoundError(
            f"IMF WEO workbook not found: {WEO_WORKBOOK_PATH}"
        )

    # Open the workbook in read-only mode.
    workbook = load_workbook(
        WEO_WORKBOOK_PATH,
        read_only=True,
        data_only=True
    )

    try:
        worksheet = workbook["Countries"]

        # -------------------------------------------------
        # 3. Locate the header row
        # -------------------------------------------------

        header_row = None

        for row in worksheet.iter_rows(
            min_row=1,
            max_row=10,
            values_only=True
        ):
            if "SERIES_CODE" in row:
                header_row = row
                break

        if header_row is None:
            raise ValueError(
                "Could not find SERIES_CODE in the IMF workbook."
            )

        # Map column names to their positions.
        column_positions = {
            column_name: position
            for position, column_name in enumerate(header_row)
            if column_name is not None
        }

        # Confirm that all required columns exist.
        required_columns = [
            "SERIES_CODE",
            "COUNTRY",
            "LATEST_ACTUAL_ANNUAL_DATA",
            "DATASET"
        ]

        for column_name in required_columns:
            if column_name not in column_positions:
                raise ValueError(
                    f"Required IMF metadata column missing: {column_name}"
                )

        # -------------------------------------------------
        # 4. Extract Ghana's metadata records
        # -------------------------------------------------

        metadata_records = []

        for row in worksheet.iter_rows(
            min_row=worksheet.min_row + 1,
            values_only=True
        ):

            country = row[column_positions["COUNTRY"]]

            # Ignore records belonging to other countries.
            if country != country_name:
                continue

            original_series_code = row[
                column_positions["SERIES_CODE"]
            ]

            # Example:
            # GHA.NGDP_RPCH.A -> NGDP_RPCH
            series_code_parts = original_series_code.split(".")

            if len(series_code_parts) != 3:
                continue

            normalized_series_code = series_code_parts[1]

            latest_actual_year = row[
                column_positions["LATEST_ACTUAL_ANNUAL_DATA"]
            ]

            dataset_release = row[
                column_positions["DATASET"]
            ]

            # Keep missing actual-year metadata as None.
            if latest_actual_year is not None:
                latest_actual_year = int(latest_actual_year)

            metadata_record = {
                "series_code": normalized_series_code,
                "original_series_code": original_series_code,
                "country_name": country,
                "latest_actual_year": latest_actual_year,
                "dataset_release": dataset_release
            }

            metadata_records.append(metadata_record)

        return metadata_records

    finally:
        # Always close the workbook, including when an error occurs.
        workbook.close()
