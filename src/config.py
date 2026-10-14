from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
INTERIM_DIR = DATA_DIR / "interim"
PROCESSED_DIR = DATA_DIR / "processed"
FIG_DIR = PROJECT_ROOT / "reports" / "figures"

RAW_NASS = RAW_DIR / "nass"
RAW_GATS = RAW_DIR / "gats"
RAW_MFP = RAW_DIR / "fsa_mfp"
RAW_NOAA = RAW_DIR / "noaa"
RAW_EIA = RAW_DIR / "eia"

# ---------------------------------------------------------------------------
# Study window: 2010-2025
# ---------------------------------------------------------------------------
START_YEAR = 2010
END_YEAR = 2025

# ---------------------------------------------------------------------------
# Market timeframe
#   pre        : Jan 2010 - Jun 2018  (before China's tariff, effective 2018-07-06)
#   disruption : Jul 2018 - Dec 2019  (ends roughly around the begininng of 2020)
#   post       : Jan 2020 - Dec 2025
# Each value is (first month, last month).
# ---------------------------------------------------------------------------
TIMEFRAME = {
    "pre": (f"{START_YEAR}-01", "2018-06"),
    "disruption": ("2018-07", "2019-12"),
    "post": ("2020-01", f"{END_YEAR}-12"),
}

# ---------------------------------------------------------------------------
# State lookup: USPS alpha <-> name <-> NOAA new Climate Divisional state code
# (nClimDiv codes from NOAA state-readme.txt; 001-048 = CONUS alphabetical)
# nClimDiv is NOAA's new Climate Divisional dataset. It's where the weather data in notebook 04 comes from.

# - What it is: NOAA's official monthly climate record for the U.S., published by NCEI (National Centers for Environmental Information). It goes back to 1895 and is built from thousands of weather stations.
# - Climate divisions: NOAA splits each state into a few climate divisions (Iowa has 9, for example). It calculates values for each division and then averages them up to whole states and regions. We use the state-level files, plus NOAA's "Soybean Belt" region.
# - What we take from it: monthly precipitation, average temperature and the Palmer Drought Severity Index (PDSI) for 2010–2025.
# - Why "n": it replaced NOAA's older divisional dataset around 2014, which used fewer stations and older methods.

# What the comment in src/config.py (line 43) means: NOAA labels states with its own 3-digit codes, not postal codes. They run alphabetically through the 48 contiguous states: 001 = Alabama … 013 = Iowa … 048 = Wyoming. The STATES list underneath that comment is a translation table between three ways of naming a state:

# ┌──────┬──────┬────────────────────┐
# │ USPS │ Name │ NOAA nClimDiv code │
# ├──────┼──────┼────────────────────┤
# │ IA   │ IOWA │ 013                │
# └──────┴──────┴────────────────────┘
# ---------------------------------------------------------------------------
STATES = [
    ("AL", "ALABAMA", "001"), ("AZ", "ARIZONA", "002"), ("AR", "ARKANSAS", "003"),
    ("CA", "CALIFORNIA", "004"), ("CO", "COLORADO", "005"), ("CT", "CONNECTICUT", "006"),
    ("DE", "DELAWARE", "007"), ("FL", "FLORIDA", "008"), ("GA", "GEORGIA", "009"),
    ("ID", "IDAHO", "010"), ("IL", "ILLINOIS", "011"), ("IN", "INDIANA", "012"),
    ("IA", "IOWA", "013"), ("KS", "KANSAS", "014"), ("KY", "KENTUCKY", "015"),
    ("LA", "LOUISIANA", "016"), ("ME", "MAINE", "017"), ("MD", "MARYLAND", "018"),
    ("MA", "MASSACHUSETTS", "019"), ("MI", "MICHIGAN", "020"), ("MN", "MINNESOTA", "021"),
    ("MS", "MISSISSIPPI", "022"), ("MO", "MISSOURI", "023"), ("MT", "MONTANA", "024"),
    ("NE", "NEBRASKA", "025"), ("NV", "NEVADA", "026"), ("NH", "NEW HAMPSHIRE", "027"),
    ("NJ", "NEW JERSEY", "028"), ("NM", "NEW MEXICO", "029"), ("NY", "NEW YORK", "030"),
    ("NC", "NORTH CAROLINA", "031"), ("ND", "NORTH DAKOTA", "032"), ("OH", "OHIO", "033"),
    ("OK", "OKLAHOMA", "034"), ("OR", "OREGON", "035"), ("PA", "PENNSYLVANIA", "036"),
    ("RI", "RHODE ISLAND", "037"), ("SC", "SOUTH CAROLINA", "038"), ("SD", "SOUTH DAKOTA", "039"),
    ("TN", "TENNESSEE", "040"), ("TX", "TEXAS", "041"), ("UT", "UTAH", "042"),
    ("VT", "VERMONT", "043"), ("VA", "VIRGINIA", "044"), ("WA", "WASHINGTON", "045"),
    ("WV", "WEST VIRGINIA", "046"), ("WI", "WISCONSIN", "047"), ("WY", "WYOMING", "048"),
]
#   NOAA codes: "STATE CODE TABLE" in
#     https://www.ncei.noaa.gov/monitoring-content/data/us/climdiv/monthly/current/state-readme.txt
#     (checked 2026-10-09: all 48 codes below match; NOAA also lists 049 Hawaii, 050 Alaska)
#   USPS codes: USPS Publication 28, Appendix B (two-letter state abbreviations)
#     https://pe.usps.com/text/pub28/28apb.htm
# Build three lookup dictionaries from the list above, e.g.
#   STATE_ALPHA_TO_NAME["IA"]  -> "IOWA"
#   STATE_NAME_TO_ALPHA["IOWA"] -> "IA"
#   NOAA_CODE_TO_ALPHA["013"]  -> "IA"
STATE_ALPHA_TO_NAME = {}
STATE_NAME_TO_ALPHA = {}
NOAA_CODE_TO_ALPHA = {}
for alpha, name, noaa_code in STATES:
    STATE_ALPHA_TO_NAME[alpha] = name
    STATE_NAME_TO_ALPHA[name] = alpha
    NOAA_CODE_TO_ALPHA[noaa_code] = alpha
