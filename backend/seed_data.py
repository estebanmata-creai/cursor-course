#!/usr/bin/env python3
"""
Seed data script to populate the database with sample products
"""

import asyncio
from decimal import Decimal
from src.products.infrastructure.database import AsyncSessionLocal, init_database, close_database
from src.products.infrastructure.models import ProductModel


async def seed_data():
    """Populate database with sample products"""
    await init_database()
    
    async with AsyncSessionLocal() as session:
        # Sample featured products
        products = [
            ProductModel(
                name="Premium Wireless Headphones",
                price=Decimal("199.99"),
                currency="USD",
                stock=50,
                min_stock=10,
                max_stock=100,
                category="Electronics",
                category_slug="electronics",
                sku="ELEC-001",
                description="High-quality wireless headphones with noise cancellation and 30-hour battery life.",
                is_active=True,
                is_featured=True
            ),
            ProductModel(
                name="Smart Fitness Watch",
                price=Decimal("299.99"),
                currency="USD",
                stock=30,
                min_stock=5,
                max_stock=50,
                category="Electronics",
                category_slug="electronics",
                sku="ELEC-002",
                description="Track your fitness goals with heart rate monitoring and GPS.",
                is_active=True,
                is_featured=True
            ),
            ProductModel(
                name="Organic Coffee Beans",
                price=Decimal("24.99"),
                currency="USD",
                stock=100,
                min_stock=20,
                max_stock=200,
                category="Food & Beverages",
                category_slug="food-beverages",
                sku="FB-001",
                description="Premium organic coffee beans, roasted to perfection.",
                is_active=True,
                is_featured=True
            ),
            ProductModel(
                name="Professional Camera",
                price=Decimal("1599.99"),
                currency="USD",
                stock=15,
                min_stock=3,
                max_stock=25,
                category="Electronics",
                category_slug="electronics",
                sku="ELEC-003",
                description="Professional DSLR camera with 4K video recording.",
                is_active=True,
                is_featured=False
            ),
            ProductModel(
                name="Yoga Mat",
                price=Decimal("39.99"),
                currency="USD",
                stock=75,
                min_stock=15,
                max_stock=100,
                category="Sports & Outdoors",
                category_slug="sports-outdoors",
                sku="SO-001",
                description="Extra thick yoga mat with non-slip surface.",
                is_active=True,
                is_featured=False
            ),
            ProductModel(
                name="Travel Backpack",
                price=Decimal("89.99"),
                currency="USD",
                stock=40,
                min_stock=8,
                max_stock=60,
                category="Travel",
                category_slug="travel",
                sku="TRAV-001",
                description="Durable travel backpack with laptop compartment and water-resistant material.",
                is_active=True,
                is_featured=True
            ),
            ProductModel(
                name="Wireless Earbuds",
                price=Decimal("129.99"),
                currency="USD",
                stock=60,
                min_stock=12,
                max_stock=80,
                category="Electronics",
                category_slug="electronics",
                sku="ELEC-004",
                description="True wireless earbuds with charging case and noise cancellation.",
                is_active=True,
                is_featured=True
            ),
            ProductModel(
                name="Running Shoes",
                price=Decimal("119.99"),
                currency="USD",
                stock=80,
                min_stock=16,
                max_stock=120,
                category="Sports & Outdoors",
                category_slug="sports-outdoors",
                sku="SO-002",
                description="Lightweight running shoes with cushioning and breathable mesh.",
                is_active=True,
                is_featured=True
            ),
        ]
        
        for product in products:
            session.add(product)
        
        await session.commit()
        print(f"✅ Successfully added {len(products)} products to the database")
        print(f"   - {sum(1 for p in products if p.is_featured)} featured products")
        print(f"   - {sum(1 for p in products if not p.is_featured)} regular products")
    
    await close_database()


if __name__ == "__main__":
    asyncio.run(seed_data())

