import argparse
import datetime as dt
import getpass
import os
import sys
import time
from pathlib import Path
 
import pandas as pd
import requests

STATE = "41" # Oregon
COUNTIES = ["005",   # Clackamas County
            "051", # Multnomah County
            "067"] # Washington County

TABLES = ["BO1001", # Age by sex
          "B15003", # Education attainment 25+
          "B18101", # Poverty status
          "B28001", # Types of computers in household
          "B28002", # 
          "B28004"] # Household Income in the Last 12 Months (in 2025 Inflation-Adjusted Dollars) by Presence and Type of Internet Subscription in Household

        
