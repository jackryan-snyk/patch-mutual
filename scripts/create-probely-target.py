#!/usr/bin/env python3
"""
Probely (Snyk API & Web) Target Creation Script
Creates a target in Probely for the AltoroJ application
"""

import os
import json
import requests
import sys
from pathlib import Path

def load_config():
    """Load configuration from probely-config.properties"""
    config_path = Path(__file__).parent.parent / "WebContent/WEB-INF/lib/probely-config.properties"
    config = {}
    
    with open(config_path, 'r') as f:
        for line in f:
            if line.strip() and not line.startswith('#'):
                key, value = line.strip().split('=', 1)
                config[key.strip()] = value.strip()
    
    return config

def create_target(config, api_token):
    """Create target in Probely"""
    url = f"{config['api.base.url']}/targets/"
    
    headers = {
        'Authorization': f'JWT {api_token}',
        'Content-Type': 'application/json',
        'Accept': 'application/json'
    }
    
    payload = {
        'site': {
            'url': config['target.url'],
            'name': config['target.name'],
            'description': config['target.description']
        },
        'scan_profile': config['scan.profile']
    }
    
    response = requests.post(url, headers=headers, json=payload)
    
    if response.status_code == 201:
        target_data = response.json()
        print(f"✅ Target created successfully!")
        print(f"Target ID: {target_data.get('id')}")
        print(f"Target URL: {target_data.get('site', {}).get('url')}")
        return target_data
    else:
        print(f"❌ Failed to create target: {response.status_code}")
        print(f"Response: {response.text}")
        return None

def main():
    config = load_config()
    api_token = os.getenv('PROBELY_API_TOKEN')
    
    if not api_token:
        print("❌ PROBELY_API_TOKEN environment variable not set")
        print("Get your API token from: https://app.probely.com")
        sys.exit(1)
    
    print("Creating Probely target for AltoroJ...")
    target = create_target(config, api_token)
    
    if target:
        print("\n📋 Next steps:")
        print("1. Visit https://app.probely.com to view your target")
        print("2. Configure authentication if needed")
        print("3. Run your first scan")

if __name__ == "__main__":
    main()
