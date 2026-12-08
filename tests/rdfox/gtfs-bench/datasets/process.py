from pathlib import Path
import pandas as pd


GTFS_SCHEMAS = {
    "agency": [
        "agency_id", "agency_name", "agency_url", "agency_timezone",
        "agency_lang", "agency_phone", "agency_fare_url", "agency_email", "cemv_support"
    ],
    "stops": [
        "stop_id", "stop_code", "stop_name", "tts_stop_name", "stop_desc", "stop_lat", "stop_lon",
        "zone_id", "stop_url", "location_type", "parent_station", "stop_timezone",
        "wheelchair_boarding", "level_id", "platform_code", "stop_access"
    ],
    "routes": [
        "route_id", "agency_id", "route_short_name", "route_long_name", "route_desc",
        "route_type", "route_url", "route_color", "route_text_color",
        "route_sort_order",
        "continuous_pickup", "continuous_drop_off", "network_id", "cemv_support"
    ],
    "trips.dlog": [
        "route_id", "service_id", "trip_id", "trip_headsign", "trip_short_name",
        "direction_id", "block_id", "shape_id", "wheelchair_accessible", "bikes_allowed", "cars_allowed", "safe_duration_factor", "safe_duration_offset"
    ],
    "stop_times": [
        "trip_id", "arrival_time", "departure_time", "stop_id", "location_group_id", "location_id", "stop_sequence",
        "stop_headsign", "start_pickup_drop_off_window", "end_pickup_drop_off_window", "pickup_type", "drop_off_type", "continuous_pickup",
        "continuous_drop_off", "shape_dist_traveled", "timepoint", "pickup_booking_rule_id", "drop_off_booking_rule_id"
    ],
    "calendar": [
        "service_id", "monday", "tuesday", "wednesday", "thursday", "friday",
        "saturday", "sunday", "start_date", "end_date"
    ],
    "calendar_dates": [
        "service_id", "date", "exception_type"
    ]
}

from pathlib import Path
import pandas as pd


def process_gtfs_directory(directory: str):
    """
    Processes GTFS CSV files in place.
    Missing columns defined in GTFS_SCHEMAS are added as empty columns.
    """

    path = Path(directory)

    if not path.exists():
        raise FileNotFoundError(f"Directory not found: {path}")

    print(f"Processing GTFS files in {path}...")

    for csv_file in path.glob("*.csv"):

        stem = csv_file.stem.lower()

        # Handle schema naming mismatch
        schema_key = "trips.dlog" if stem == "trips" else stem

        if schema_key not in GTFS_SCHEMAS:
            print(f"Skipping {csv_file.name} (no schema defined)")
            continue

        print(f"Processing {csv_file.name}...")

        df = pd.read_csv(
            csv_file,
            dtype=str,
            encoding="utf-8-sig"
        )

        expected = GTFS_SCHEMAS[schema_key]

        missing = [col for col in expected if col not in df.columns]

        if missing:
            print(f" └─ Injecting missing columns: {missing}")

            for col in missing:
                df[col] = None

        # Enforce schema order
        df = df.reindex(columns=expected)

        # Overwrite original file
        df.to_csv(
            csv_file,
            index=False,
            encoding="utf-8"
        )

        print(f" └─ Updated {csv_file.name}")

    print("\nGTFS pre-processing complete!")


process_gtfs_directory(".")