from dhanhq import DhanContext, dhanhq
from config import CLIENT_ID, ACCESS_TOKEN

# Create authenticated context
context = DhanContext(CLIENT_ID, ACCESS_TOKEN)

# Create Dhan client
dhan = dhanhq(context)

print("✅ Connected Successfully!")

# Test API
response = dhan.get_fund_limits()
print(response)
