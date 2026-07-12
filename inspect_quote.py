from dhanhq import DhanContext, dhanhq
from config import CLIENT_ID, ACCESS_TOKEN
import inspect

context = DhanContext(CLIENT_ID, ACCESS_TOKEN)
dhan = dhanhq(context)

print(inspect.signature(dhan.quote_data))
