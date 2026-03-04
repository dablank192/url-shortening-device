from fastapi import Request



#GET USER'S DATA FROM HEADERS
def get_headers(request: Request):

    user_agent = request.headers.get("user-agent", "Unknown")
    forwarded_for = request.headers.get("X-forwarded-for")

    if forwarded_for:
        ip_address = forwarded_for.split(",")[0].strip()
    else:
        ip_address = request.client.host if request.client else "Unknown"

    header_data = {"user_agent": user_agent, "ip_address": ip_address}

    return header_data


    