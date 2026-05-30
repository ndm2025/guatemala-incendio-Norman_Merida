#!/usr/bin/env python3
"""
Environment Setup Script for Guatemala Fire Detection System
Validates dependencies, environment variables, and downloads initial data.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv


# Colors for terminal output
class Colors:
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BLUE = "\033[94m"
    END = "\033[0m"
    BOLD = "\033[1m"


def print_header(text):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'=' * 60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text:^60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 60}{Colors.END}\n")


def print_success(text):
    print(f"{Colors.GREEN}✓{Colors.END} {text}")


def print_warning(text):
    print(f"{Colors.YELLOW}⚠{Colors.END} {text}")


def print_error(text):
    print(f"{Colors.RED}✗{Colors.END} {text}")


def check_python_version():
    """Verify Python version >= 3.9"""
    print_header("Checking Python Version")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print_success(f"Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print_error(
            f"Python {version.major}.{version.minor}.{version.micro} - Required: 3.9+"
        )
        return False


def check_dependencies():
    """Verify critical dependencies are installed"""
    print_header("Checking Dependencies")
    critical_deps = [
        ("torch", "PyTorch"),
        ("transformers", "Transformers"),
        ("pandas", "Pandas"),
        ("numpy", "NumPy"),
        ("sklearn", "Scikit-learn"),
        ("fastapi", "FastAPI"),
        ("streamlit", "Streamlit"),
        ("ee", "Earth Engine API"),
        ("rasterio", "Rasterio"),
        ("geopandas", "GeoPandas"),
        ("folium", "Folium"),
    ]

    all_ok = True
    for module_name, display_name in critical_deps:
        try:
            __import__(module_name)
            print_success(f"{display_name} installed")
        except ImportError:
            print_error(f"{display_name} NOT installed")
            all_ok = False

    return all_ok


def check_env_file():
    """Verify .env file exists and has required keys"""
    print_header("Checking Environment Variables")

    env_path = Path(".env")
    if not env_path.exists():
        print_error(".env file NOT found")
        print_warning("Run: cp .env.example .env")
        print_warning("Then edit .env with your API keys")
        return False

    print_success(".env file found")

    # Load environment variables
    load_dotenv()

    required_vars = {
        "MAP_KEY": "NASA FIRMS API Key",
        "HF_TOKEN": "Hugging Face Token",
    }

    all_ok = True
    for var, description in required_vars.items():
        value = os.getenv(var)
        if not value or value == f"your_{var.lower()}_here" or "your_" in value:
            print_warning(f"{description} ({var}) - NOT configured")
            all_ok = False
        else:
            masked = (
                value[:4] + "*" * (len(value) - 8) + value[-4:]
                if len(value) > 8
                else "***"
            )
            print_success(f"{description} ({var}) = {masked}")

    return all_ok


def create_directories():
    """Create required directory structure"""
    print_header("Creating Directory Structure")

    directories = [
        "data/raw",
        "data/processed",
        "data/outputs",
        "models",
        "visualizations",
        "api/logs",
        "notebooks",
    ]

    for dir_path in directories:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        print_success(f"Created/verified: {dir_path}/")

    return True


def validate_nasa_firms_access():
    """Test NASA FIRMS API access"""
    print_header("Validating NASA FIRMS API Access")

    map_key = os.getenv("MAP_KEY")
    if not map_key or "your_" in map_key:
        print_warning("NASA FIRMS API key not configured - skipping validation")
        print_warning("Get your key: https://firms.modaps.eosdis.nasa.gov/api/map_key/")
        return False

    try:
        import requests

        # Test with a small request (last 24 hours, small area)
        url = f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/{map_key}/VIIRS_SNPP_NRT/world/1/15.5,-90.5,15.6,-90.4"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            print_success("NASA FIRMS API access validated")
            return True
        else:
            print_error(f"NASA FIRMS API error: HTTP {response.status_code}")
            print_warning("Check your MAP_KEY in .env")
            return False
    except Exception as e:
        print_error(f"NASA FIRMS API validation failed: {str(e)}")
        return False


def main():
    """Run all setup checks"""
    print_header("Guatemala Fire Detection System - Environment Setup")

    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Environment File", check_env_file),
        ("Directory Structure", create_directories),
        ("NASA FIRMS API", validate_nasa_firms_access),
    ]

    results = {}
    for name, check_func in checks:
        results[name] = check_func()

    # Summary
    print_header("Setup Summary")
    for name, passed in results.items():
        if passed:
            print_success(f"{name}: PASSED")
        else:
            print_warning(f"{name}: FAILED or SKIPPED")

    all_passed = all(results.values())

    if all_passed:
        print(
            f"\n{Colors.GREEN}{Colors.BOLD}🎉 Environment setup complete!{Colors.END}"
        )
        print(f"\n{Colors.BLUE}Next steps:{Colors.END}")
        print("  1. Run: python scripts/download_firms_data.py")
        print("  2. Start Phase 1: Data Processing")
    else:
        print(
            f"\n{Colors.YELLOW}{Colors.BOLD}⚠ Setup incomplete - review warnings above{Colors.END}"
        )
        if not results["Environment File"] or not results["NASA FIRMS API"]:
            print(f"\n{Colors.BLUE}Required actions:{Colors.END}")
            print(
                "  1. Register for NASA FIRMS API key: https://firms.modaps.eosdis.nasa.gov/api/map_key/"
            )
            print("  2. Get Hugging Face token: https://huggingface.co/settings/tokens")
            print("  3. Update .env with your keys")
            print("  4. Re-run: python scripts/setup_environment.py")

    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
