from dhanhq import dhanhq
from config import CLIENT_ID, ACCESS_TOKEN

dhan = dhanhq(CLIENT_ID, ACCESS_TOKEN)


def get_live_price(security_id, exchange_segment="NSE_EQ"):

    try:

        data = dhan.quote_data(
            securities={
                exchange_segment: [security_id]
            }
        )

        return data

    except Exception as e:

        print(e)

        return None