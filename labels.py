#!/usr/bin/env python3
"""Switchboard Exercise - Labels Update"""

import requests
import os
from dotenv import load_dotenv


def apply_label(name, auth):
    """Method to apply a new label to phone numbers"""
    
    phones_url = 'https://api.oneswitchboard.com/v1/phones'
    update_labels_url = 'https://api.oneswitchboard.com/v1/phones/update_labels'

    # Fetch phone numbers
    response = requests.get(phones_url, auth=auth)
    if response.status_code == 200:
        data = response.json().get("data", {})
        if not data:
            print("No phone numbers found.")
            return
        
        # Extract phone IDs
        phones = data.get("page", [])
        
        # Apply label to first ten phone numbers
        for phone in phones[:10]:
            payload = {
                "phone_number": phone["number"],
                "action": "add",
                "label_names": [name]
            }
            update_response = requests.post(update_labels_url, auth=auth, json=payload)
            if update_response.status_code == 200:
                print(f"Label applied to phone number {phone['number']} successfully.")
            else:
                print(f"Failed to apply label to phone number {phone['number']}. Status code: {update_response.status_code}")


def main():
    load_dotenv('.env.local')
    auth = (os.getenv("API_ACCOUNT_ID"), os.getenv("API_SECRET_KEY"))
    apply_label("Thomas More Supporter", auth)


if __name__ == "__main__":
    main()
