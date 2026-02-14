#!/usr/bin/env python3
"""Switchboard Exercise - Report"""

from datetime import datetime
from dateutil.relativedelta import relativedelta
import requests
import os
from dotenv import load_dotenv


def fetch_broadcasts():
    """Method to fetch broadcasts from the Switchboard API with pagination and filtering for the past 12 months."""

    load_dotenv('.env.local')
    auth = (os.getenv("API_ACCOUNT_ID"), os.getenv("API_SECRET_KEY"))

    # Filter for past 12 months
    past_twelve_months = (datetime.now() - relativedelta(months=12)).strftime("%Y-%m-%d")
    url = f'https://api.oneswitchboard.com/v1/broadcasts?filter=created_at%3E%22{past_twelve_months}%22'

    all_broadcasts = []

    while url:
        # API request to fetch broadcasts with authentication
        response = requests.get(url, auth=auth)
        result = response.json()

        # Extract broadcasts and pagination info from the response
        data = result.get("data", {})
        page = data.get("page", [])

        # Append the current page of broadcasts to the all_broadcasts list
        all_broadcasts.extend(page)

        # Get the next page URL from the response
        next_page = data.get("next_page")

        # Ensure the filter is included in the next page URL if it exists
        # QUESTION: Why doesn't API include the filter in the next_page URL?
        if next_page:
            url = f'{next_page}&filter=created_at%3E%22{past_twelve_months}%22'
        else:
            url = None

    print(f"Total Broadcasts Sent Over Past 12 Months: {len(all_broadcasts)}")
    return all_broadcasts


def generate_report(broadcasts):
    """Method to generate a report that shows the number of text messages sent by month over the last 12 months"""

    # Create a dictionary to hold the count of text messages sent by month
    monthly_counts = {}

    for broadcast in broadcasts:
        created_at = broadcast.get("created_at")
        if created_at:
            # Extract the month and year from the created_at timestamp
            month_year = datetime.strptime(created_at, "%Y-%m-%dT%H:%M:%S.%fZ").strftime("%Y-%m")
            # Increment the count for the corresponding month and year
            monthly_counts[month_year] = monthly_counts.get(month_year, 0) + 1

    # Print report
    print("Text Messages Sent by Month Over Past 12 Months:")
    for month_year in sorted(monthly_counts.keys()):
        print(f"{month_year}: {monthly_counts[month_year]} messages")


def main():
    broadcasts = fetch_broadcasts()
    generate_report(broadcasts)


if __name__ == "__main__":
    main()
