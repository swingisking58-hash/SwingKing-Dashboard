from datetime import datetime


def get_market_status():

    now = datetime.now()

    if now.weekday() >= 5:
        return "🔴 MARKET CLOSED"

    if (
        (now.hour > 9 or (now.hour == 9 and now.minute >= 15))
        and
        (now.hour < 15 or (now.hour == 15 and now.minute <= 30))
    ):
        return "🟢 MARKET OPEN"

    return "🔴 MARKET CLOSED"