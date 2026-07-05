import pandas as pd
import numpy as np

# 1. PRODUCTION DEMAND DATA
demand_data = {
    'Product_Name': ['Product_A', 'Product_B', 'Product_C'],
    'Target_Demand_Units': [1200, 800, 1500],
    'Machine_Hours_Per_Unit': [0.5, 0.75, 0.4],
    'Material_X_Required_Per_Unit': [2, 3, 1] 
}
df_plan = pd.DataFrame(demand_data)

# CURRENT INVENTORY SITUATION (Simulated Warehouse Status)
CURRENT_STOCK_MATERIAL_X = 3500  # On-hand inventory in warehouse
SAFETY_STOCK_TARGET = 500        # Minimum safety stock required to be left in warehouse

print("=== 1. INITIAL PRODUCTION DEMAND ===")
print(df_plan.to_string(index=False), "\n")

# =========================================================================
# 2. MRP LOGIC (MATERIAL REQUIREMENTS PLANNING)
# =========================================================================
# Calculate Gross Requirement for each product
df_plan['Gross_Requirement_Material_X'] = df_plan['Target_Demand_Units'] * df_plan['Material_X_Required_Per_Unit']
total_gross_requirement = df_plan['Gross_Requirement_Material_X'].sum()

print("=== 2. MATERIAL REQUIREMENTS PLANNING (MRP) FOR MATERIAL X ===")
print(f"Total Gross Requirement from Demand : {total_gross_requirement} Units")
print(f"Current On-Hand Stock in Warehouse  : {CURRENT_STOCK_MATERIAL_X} Units")
print(f"Safety Stock Target Requirement     : {SAFETY_STOCK_TARGET} Units")

# MRP Equation: Net Requirement = Gross Requirement + Safety Stock - On Hand Stock
total_net_requirement = total_gross_requirement + SAFETY_STOCK_TARGET - CURRENT_STOCK_MATERIAL_X

print("-" * 60)
if total_net_requirement > 0:
    print(f"🚨 STATUS: MATERIAL SHORTAGE DETECTED!")
    print(f"👉 Net Requirement to Order (Net MRP) : {total_net_requirement} Units")
    print(f"💡 Action Item: Release Purchase Order (PO) for exactly {total_net_requirement} units immediately.")
else:
    print("✅ STATUS: MATERIAL SUFFICIENT")
    print("👉 Current stock covers production and maintains safety stock targets. No PO needed.")
print("-" * 60)
