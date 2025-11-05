#!/usr/bin/env python
"""
Seed script to populate the database with initial data.
Run with: python seed_data.py
"""
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from assets.models import Region, User, Asset


def seed_data():
    print("Starting data seeding...")
    
    # Clear existing data
    print("Clearing existing data...")
    Asset.objects.all().delete()
    User.objects.all().delete()
    Region.objects.all().delete()
    
    # Create Regions
    print("Creating regions...")
    regions_data = ['North', 'South', 'East', 'West', 'Central']
    regions = {}
    for region_name in regions_data:
        region = Region.objects.create(name=region_name)
        regions[region_name] = region
        print(f"  Created region: {region_name}")
    
    # Create Users
    print("Creating users...")
    users_data = [
        {
            'name': 'John Admin',
            'email': 'admin@example.com',
        },
        {
            'name': 'Jane Supervisor',
            'email': 'supervisor@example.com',
        },
        {
            'name': 'Bob User',
            'email': 'user@example.com',
        }
    ]
    
    users = {}
    for user_data in users_data:
        user = User.objects.create(**user_data)
        users[user_data['name']] = user
        print(f"  Created user: {user_data['name']}")
    
    # Create Assets
    print("Creating assets...")
    assets_data = [
        {
            'name': 'iPhone 14',
            'serial_number': 'ASSET001',
            'region': regions['East']
        },
        {
            'name': 'Galaxy Tab',
            'serial_number': 'ASSET002',
            'region': regions['South']
        }
    ]
    
    for asset_data in assets_data:
        asset = Asset.objects.create(**asset_data)
        print(f"  Created asset: {asset_data['name']} ({asset_data['serial_number']})")
    
    print("\nData seeding completed successfully!")
    print(f"Created {Region.objects.count()} regions")
    print(f"Created {User.objects.count()} users")
    print(f"Created {Asset.objects.count()} assets")


if __name__ == '__main__':
    seed_data()
