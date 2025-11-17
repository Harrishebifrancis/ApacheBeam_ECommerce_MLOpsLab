#!/usr/bin/env python3
"""
Standalone script to analyze Apache Beam pipeline results
Works with both JSON and Python dict format outputs
"""

import json
import ast
import os

def safe_load_line(line):
    """Try to load a line as JSON, fallback to ast.literal_eval for Python dicts"""
    line = line.strip()
    if not line:
        return None
    
    try:
        # First try JSON
        return json.loads(line)
    except json.JSONDecodeError:
        try:
            # Fallback to Python dict format
            return ast.literal_eval(line)
        except:
            return None

def analyze_results():
    """Analyze pipeline outputs with format detection"""
    
    print("\n" + "="*60)
    print("ANALYZING PIPELINE RESULTS")
    print("="*60 + "\n")
    
    # Check if output directory exists
    if not os.path.exists('output'):
        print("❌ Output directory not found. Please run the pipeline first.")
        return
    
    # Analyze customer metrics
    try:
        with open('output/customer_metrics.json', 'r') as f:
            customers = []
            for line in f:
                data = safe_load_line(line)
                if data:
                    customers.append(data)
        
        if customers:
            # Find top customers
            top_customers = sorted(customers, key=lambda x: x.get('total_spent', 0), reverse=True)[:5]
            print("🏆 Top 5 Customers by Revenue:")
            for i, customer in enumerate(top_customers, 1):
                print(f"  {i}. {customer['customer_id']}: ${customer['total_spent']:,.2f}")
            
            # Customer statistics
            total_customers = len(customers)
            avg_spend = sum(c.get('total_spent', 0) for c in customers) / total_customers if total_customers > 0 else 0
            print(f"\n📊 Customer Statistics:")
            print(f"  • Total Customers: {total_customers}")
            print(f"  • Average Customer Spend: ${avg_spend:,.2f}")
    except FileNotFoundError:
        print("⚠️  Customer metrics file not found")
    except Exception as e:
        print(f"⚠️  Error reading customer metrics: {e}")
    
    # Analyze category revenue
    try:
        with open('output/category_revenue.json', 'r') as f:
            categories = []
            for line in f:
                data = safe_load_line(line)
                if data:
                    categories.append(data)
        
        if categories:
            print("\n💰 Revenue by Category:")
            total_rev = sum(cat.get('total_revenue', 0) for cat in categories)
            for cat in sorted(categories, key=lambda x: x.get('total_revenue', 0), reverse=True):
                revenue = cat.get('total_revenue', 0)
                percentage = (revenue / total_rev * 100) if total_rev > 0 else 0
                print(f"  • {cat['category']}: ${revenue:,.2f} ({percentage:.1f}%)")
    except FileNotFoundError:
        print("⚠️  Category revenue file not found")
    except Exception as e:
        print(f"⚠️  Error reading category revenue: {e}")
    
    # Analyze hourly patterns
    try:
        with open('output/hourly_transactions.json', 'r') as f:
            hourly = []
            for line in f:
                data = safe_load_line(line)
                if data:
                    hourly.append(data)
        
        if hourly:
            peak_hour = max(hourly, key=lambda x: x.get('transaction_count', 0))
            total_transactions = sum(h.get('transaction_count', 0) for h in hourly)
            
            print(f"\n⏰ Transaction Timing Analysis:")
            print(f"  • Peak Shopping Hour: {peak_hour['hour']:02d}:00 with {peak_hour['transaction_count']} transactions")
            print(f"  • Total Transactions Analyzed: {total_transactions}")
            
            # Show distribution
            print("\n📈 Hourly Distribution (Top 5 hours):")
            for h in sorted(hourly, key=lambda x: x.get('transaction_count', 0), reverse=True)[:5]:
                hour = h['hour']
                count = h.get('transaction_count', 0)
                print(f"  • {hour:02d}:00 - {count} transactions")
    except FileNotFoundError:
        print("⚠️  Hourly transactions file not found")
    except Exception as e:
        print(f"⚠️  Error reading hourly data: {e}")
    
    # Analyze product metrics
    try:
        with open('output/product_metrics.json', 'r') as f:
            products = []
            for line in f:
                data = safe_load_line(line)
                if data:
                    products.append(data)
        
        if products:
            top_products = sorted(products, key=lambda x: x.get('total_revenue', 0), reverse=True)[:5]
            print("\n🎯 Top 5 Best-Selling Products:")
            for i, product in enumerate(top_products, 1):
                revenue = product.get('total_revenue', 0)
                units = product.get('units_sold', 0)
                customers = product.get('unique_customers', 0)
                print(f"  {i}. {product['product_id']}: ${revenue:,.2f} ({units} units, {customers} customers)")
    except FileNotFoundError:
        print("⚠️  Product metrics file not found")
    except Exception as e:
        print(f"⚠️  Error reading product metrics: {e}")
    
    # Check for invalid records
    try:
        with open('output/invalid_records.json', 'r') as f:
            invalid_count = sum(1 for line in f if line.strip())
            if invalid_count > 0:
                print(f"\n⚠️  Data Quality Alert: {invalid_count} invalid records detected")
            else:
                print(f"\n✅ Data Quality: No invalid records found")
    except FileNotFoundError:
        print("\n✅ Data Quality: No invalid records file (all records valid)")
    except Exception as e:
        print(f"⚠️  Error checking invalid records: {e}")
    
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE")
    print("="*60)

if __name__ == '__main__':
    analyze_results()
    print("\n✨ Analysis completed successfully!")