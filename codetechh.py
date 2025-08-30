# Intelligent Guidance for Savings, Taxes, and Investments

# Fixed input profit
profit = 100000

print("---- Intelligent Financial Guidance ----")
print(f"Total Profit: ₹{profit}\n")

# Simple allocation rules
savings = profit * 0.30   # 30% for savings
taxes   = profit * 0.20   # 20% for taxes
invest  = profit * 0.50   # 50% for investments

print(f"Recommended Savings : ₹{savings:.2f}")
print(f"Estimated Taxes     : ₹{taxes:.2f}")
print(f"Suggested Investment: ₹{invest:.2f}")

# Guidance messages
if savings < 20000:
    print("\nTip: Try to increase your savings for better financial security.")
else:
    print("\nGood! Your savings are on track.")

if invest > savings:
    print("Smart! You’re prioritizing investments for long-term growth.")
else:
    print("Consider investing more for future wealth creation.")
