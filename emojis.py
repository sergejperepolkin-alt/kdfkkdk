E_PLANE    = "6028346797368283073"
E_STAR     = "6028338546736107668"
E_SETTINGS = "6032742198179532882"
E_BACK     = "5960671702059848143"
E_INPUT    = "6039779802741739617"
E_ATTACH   = "6039451237743595514"
E_KEYBOARD = "6039404727542747508"
E_ARROW    = "6037622221625626773"
E_LOCK_OFF = "6037496202990194718"
E_LOCK_ON  = "6037249452824072506"
E_ROBOT    = "6030400221232501136"
E_EYE      = "6037397706505195857"
E_PHONE    = "6039605143601680423"
E_PHPLUS   = "6037418554276452311"
E_MSG      = "6030784887093464891"
E_PROFILE  = "6032693626394382504"
E_GIFT     = "6037175527846975726"
E_LIKE     = "6041720006973067267"
E_DISLIKE  = "6041716699848249286"
E_BOLT     = "5881806211195605908"
E_DOLLAR   = "5902206159095339799"
E_BEELINE  = "5308018766796303131"

import phonenumbers

def e(eid, ch="⭐"):
    return f'<tg-emoji emoji-id="{eid}">{ch}</tg-emoji>'


def proverit_nomer(nomer):
    cleaned = nomer.replace(' ','').replace('-','').replace('(','').replace(')','')
    if not cleaned.startswith('+7') or len(cleaned) != 12:
        return False
    try:
        parsed = phonenumbers.parse(cleaned, "RU")
        return phonenumbers.is_valid_number(parsed)
    except Exception:
        return False


def tolko_cifry_i_plus(tekst):
    return all(c.isdigit() or c == '+' for c in tekst)

