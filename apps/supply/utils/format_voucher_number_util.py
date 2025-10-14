
@staticmethod
def format_voucher_number(number):
    number_str = str(number)
    if len(number_str) > 8:
        raise ValueError("Voucher number cannot have more than 8 digits")
    return number_str.zfill(8)