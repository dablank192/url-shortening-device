from hashids import Hashids

# import secrets
# secret = secrets.token_urlsafe(32)
# print(secret)

SALT = "M8hVimKI17g4_8umT_rIGOWh4v6eLr_TA2YASAmzJ5c" #PUT THIS TO .ENV 

hashids_inst = Hashids(salt= SALT, min_length= 6)

#ENCODE URL WITH URL'S ID
def encoded_url(url_id: int):
    return hashids_inst.encode(url_id)


def shorten_url(url_id: int, base_domain: str):
    encoded = encoded_url(url_id)

    shortened_url = f"{encoded}"

    return shortened_url
