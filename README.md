# Switchboard API Exercise

Python scripts for interacting with the [Switchboard API](https://api.oneswitchboard.com/v1/docs) to manage broadcasts, phone numbers, and labels.

## Overview

This project contains two main scripts:

- **report.py** - Generates a monthly report of text message broadcasts sent over the past 12 months
- **labels.py** - Applies labels to phone numbers in your Switchboard account

## Prerequisites

- Python 3.x
- Switchboard API credentials (Account ID and Secret Key)

## Setup

1. **Install dependencies:**
   ```bash
   pip install requests python-dotenv python-dateutil
   ```

2. **Configure environment variables:**

   Create a `.env.local` file in the project root with your Switchboard API credentials:
   ```env
   API_ACCOUNT_ID=your_account_id_here
   API_SECRET_KEY=your_secret_key_here
   ```

   > **Important:** Never commit `.env.local` to version control. This file is already in `.gitignore`.

## Usage

### Generate Broadcast Report

Fetches all broadcasts from the past 12 months and displays the count of messages sent per month:

```bash
python report.py
```

**Output:**
```
Total Broadcasts Sent Over Past 12 Months: 142
Text Messages Sent by Month Over Past 12 Months:
2025-02: 12 messages
2025-03: 18 messages
2025-04: 15 messages
...
```

**Features:**
- Handles API pagination automatically
- Filters broadcasts to the past 12 months
- Groups results by month and year

### Apply Labels to Phone Numbers

Applies a specified label to the first 10 phone numbers in your account:

```bash
python labels.py
```

**Features:**
- Fetches phone numbers from your Switchboard account
- Applies the label "Thomas More Supporter" to the first 10 phone numbers
- Reports success/failure for each phone number

**To customize the label:**
Edit line 43 in `labels.py`:
```python
apply_label("Your Label Name Here", auth)
```

## API Endpoints Used

### report.py
- `GET /v1/broadcasts` - List broadcasts with date filtering

### labels.py
- `GET /v1/phones` - List phone numbers
- `POST /v1/phones/update_labels` - Add or remove labels from phone numbers

## Project Structure

```
switch-exercise/
├── .env.local          # API credentials (not in git)
├── .gitignore          # Git ignore rules
├── README.md           # This file
├── report.py           # Broadcast reporting script
└── labels.py           # Label management script
```

## Notes

- Both scripts use HTTP Basic Authentication with your Switchboard API credentials
- The report script processes all pages of broadcasts automatically
- The labels script currently only processes the first page of phone numbers (first 10)
- All timestamps are in UTC

## API Documentation

For more information about the Switchboard API, see the [official documentation](https://api.oneswitchboard.com/v1/docs).
