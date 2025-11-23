"""Utility functions for data handling."""
from dataclasses import dataclass
from typing import List
import csv

@dataclass
class Email:
    """Email data structure."""
    email_id: int
    customer_id: str
    subject: str
    body: str
    tag: str = None

def load_csv(filepath: str) -> List[Email]:
    """Load emails from CSV file."""
    emails = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                email = Email(
                    email_id=int(row['email_id']),
                    customer_id=row['customer_id'],
                    subject=row['subject'],
                    body=row['body'],
                    tag=row.get('tag')
                )
                emails.append(email)
        print(f"✓ Loaded {len(emails)} emails from {filepath}")
        return emails
    except FileNotFoundError:
        print(f"✗ File not found: {filepath}")
        return []

def save_results(results: List[dict], filepath: str):
    """Save results to CSV."""
    if not results:
        print("No results to save")
        return
    
    keys = results[0].keys()
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(results)
    print(f"✓ Saved {len(results)} results to {filepath}")