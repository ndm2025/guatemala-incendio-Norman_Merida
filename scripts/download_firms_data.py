#!/usr/bin/env python3
"""
NASA FIRMS Data Download Script for Guatemala (2014-2024)
Downloads historical fire detection data from VIIRS and MODIS satellites.
"""

import os
import sys
import time
import requests
from pathlib import Path
from datetime import datetime, timedelta
from dotenv import load_dotenv
import pandas as pd

# Load environment variables
load_dotenv()
MAP_KEY = os.getenv("MAP_KEY")


# Colors for terminal output
class Colors:
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BLUE = "\033[94m"
    END = "\033[0m"
    BOLD = "\033[1m"


def print_header(text):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'=' * 70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text:^70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 70}{Colors.END}\n")


def print_success(text):
    print(f"{Colors.GREEN}✓{Colors.END} {text}")


def print_warning(text):
    print(f"{Colors.YELLOW}⚠{Colors.END} {text}")


def print_error(text):
    print(f"{Colors.RED}✗{Colors.END} {text}")


def print_info(text):
    print(f"{Colors.BLUE}ℹ{Colors.END} {text}")


def download_firms_data(
    satellite="VIIRS_SNPP_NRT", start_date="2024-01-01", end_date="2024-12-31"
):
    """
    Download NASA FIRMS data for Guatemala

    Args:
        satellite: VIIRS_SNPP_NRT or MODIS_NRT
        start_date: Start date (YYYY-MM-DD)
        end_date: End date (YYYY-MM-DD)

    Guatemala Bounding Box:
        North: 17.82°N
        South: 13.74°N
        West: -92.23°W
        East: -88.23°W
    """

    if not MAP_KEY or "your_" in MAP_KEY:
        print_error("NASA FIRMS API key not configured in .env")
        print_info("Get your key: https://firms.modaps.eosdis.nasa.gov/api/map_key/")
        sys.exit(1)

    print_header(f"Downloading {satellite} Data for Guatemala")
    print_info(f"Date range: {start_date} to {end_date}")

    # Guatemala bounding box
    bbox = "-92.23,13.74,-88.23,17.82"  # west,south,east,north

    # FIRMS API endpoint for area
    # Format: /area/csv/{MAP_KEY}/{source}/{area_type}/{bbox}/{day_range}
    # Using date range instead of day_range (max 10 days rolling)

    # Since FIRMS API limits to 10 days per request, we need to chunk
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")

    all_data = []
    current_date = start
    chunk_days = 10  # FIRMS API limit

    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    total_chunks = ((end - start).days // chunk_days) + 1
    chunk_num = 0

    print_info(f"Total chunks to download: {total_chunks}")

    while current_date <= end:
        chunk_num += 1
        chunk_end = min(current_date + timedelta(days=chunk_days - 1), end)

        # Calculate days from today (FIRMS requires this format)
        days_ago = (datetime.now() - chunk_end).days
        if days_ago < 0:
            days_ago = 1  # If future date, use 1 day

        url = f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/{MAP_KEY}/{satellite}/world/{days_ago}/{bbox}"

        print_info(
            f"Chunk {chunk_num}/{total_chunks}: {current_date.strftime('%Y-%m-%d')} to {chunk_end.strftime('%Y-%m-%d')}"
        )

        try:
            response = requests.get(url, timeout=30)

            if response.status_code == 200:
                # Save chunk to file
                chunk_file = (
                    output_dir
                    / f"firms_{satellite}_{current_date.strftime('%Y%m%d')}_{chunk_end.strftime('%Y%m%d')}.csv"
                )
                chunk_file.write_text(response.text)
                print_success(f"Downloaded: {chunk_file.name}")

                # Append to all_data
                if response.text.strip():
                    all_data.append(response.text)

                time.sleep(1)  # Rate limiting - be nice to NASA servers
            else:
                print_error(f"HTTP {response.status_code}: {response.text[:100]}")

        except Exception as e:
            print_error(f"Download failed: {str(e)}")

        current_date = chunk_end + timedelta(days=1)

    # Merge all chunks
    if all_data:
        print_header("Merging Downloaded Data")
        merged_file = output_dir / f"firms_{satellite}_guatemala_2014_2024.csv"

        # Combine, keeping only one header
        header = all_data[0].split("\n")[0]
        data_lines = [header]

        for chunk in all_data:
            lines = chunk.strip().split("\n")
            if len(lines) > 1:  # Skip header
                data_lines.extend(lines[1:])

        merged_content = "\n".join(data_lines)
        merged_file.write_text(merged_content)

        print_success(f"Merged file: {merged_file}")
        print_info(f"Total lines: {len(data_lines) - 1:,}")  # -1 for header

        # Basic stats
        try:
            df = pd.read_csv(merged_file)
            print_info(f"Fire detections: {len(df):,}")
            print_info(f"Date range: {df['acq_date'].min()} to {df['acq_date'].max()}")
            print_info(
                f"Columns: {', '.join(df.columns[:5])}... (total: {len(df.columns)})"
            )
        except Exception as e:
            print_warning(f"Could not read merged CSV: {str(e)}")
    else:
        print_warning("No data downloaded")

    print_header("Download Complete")
    print_success("Data ready for processing (Phase 1)")


def main():
    """Main entry point"""
    print_header("NASA FIRMS Data Downloader - Guatemala Fire Detection")

    # Download VIIRS data (higher resolution, 2012-present)
    download_firms_data(
        satellite="VIIRS_SNPP_NRT", start_date="2014-01-01", end_date="2024-12-31"
    )

    # Optionally download MODIS data (longer historical, lower resolution)
    # download_firms_data(
    #     satellite='MODIS_NRT',
    #     start_date='2014-01-01',
    #     end_date='2024-12-31'
    # )


if __name__ == "__main__":
    main()
