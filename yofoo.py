
################################################################
# YOFOO — A MINIMAL MODERN DOMAIN INFORMATION TOOL             #
# IN THE NAME OF ALLAH, THE MOST GRACIOUS, THE MOST MERCIFUL.  #
################################################################
try:
    import whois
except ModuleNotFoundError:
    print('[MODULE ERROR] THE REQUIRED \'PYTYON-WHOIS\' MODULE IS NOT INSTALLED. PLEASE INSTALL IT VIA \'pip install python-whois\' .')
import os
import argparse
import re
import socket
import contextlib
import sys
from datetime import datetime

version: str = '0.8.0'
header: str = (
    '——————————————————————————————————————————————————————\n'
    f'\033[96mYOFOO\033[0m — '
    f'\033[97mA MINIMAL MODERN DOMAIN INFO TOOL\033[0m '
    f'\033[93m-- V{version}\033[0m'
    '\n——————————————————————————————————————————————————————'
)
indent: str = "    "
whois_timeout: int =  20

# trying to import colorama
colorama_avaliable: bool = False
try:
    from colorama import Fore, Back, init, Style
    init(autoreset=True)
    colorama_avaliable = True
except ModuleNotFoundError:
    colorama_avaliable = False
if not sys.stdout.isatty():
    colorama_avaliable = False

# defining colors with no-color fallback if colorama does not exist
red = Fore.LIGHTRED_EX + Style.BRIGHT if colorama_avaliable else ''
cyn = Fore.CYAN if colorama_avaliable else ''
blu = Fore.LIGHTBLUE_EX if colorama_avaliable else ''
grn = Fore.GREEN if colorama_avaliable else ''
yel = Fore.YELLOW if colorama_avaliable else ''
mag = Fore.MAGENTA if colorama_avaliable else ''
# to generate colorful errors
def colored_error(value: str, color=red, error_val='ERROR') -> None:
    print(color + f'[{error_val}]' + red + f' {value}')

# we need to flag some TLDs because of their unpredictable and/or unreliable responses
def domain_flag(target) -> bool:
    target_quircky:bool = False
    tld: str = target.split('.')[-1]
    # TLDs known for restrictive, minimal or missing responses.
    quircky_tlds: list = [
        "eu",
        "de",
        "ro",
        "es",
        "uk",
        "ch",
        "li",
        "fr",
        "az",
        "pk",
        "be",
        "co",
        "io",
        "cn",
        "ru",
        "it",
        "il",
        "jp"
  ]
    if tld in quircky_tlds:
        target_quircky: bool = True
    return target_quircky

# function to normalize different kinds of date and string values
def normalize(value) -> list | str | None:
    # for dates
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d %H:%M:%S")
    # for strings
    if isinstance(value, str):
        return [value]
    elif value is None:
        return []
    else:
        return value
    return []

# parsing raw data as a fallback option, this function is needed
# to compensate for limited data that python-whois provides by default.
# record.text is where the raw whois response is stored in string/text form
def raw_parse_fallback(record, match, match_secondary, split_var, split_val) -> list:
    output: list = []
    for line in record.text.splitlines():
        result: str = re.search(match, line, re.IGNORECASE)
        if result:
            output_item: str = line.split(split_var)[split_val]
            if match_secondary in output_item:
                output.append(output_item)
    return list(dict.fromkeys(output))


# gathering information from whois response
def gather_info(record, target='') -> tuple:
    dom_name: str  = record.domain_name or target.upper()
    registrar: str = record.registrar
    reseller: str  = record.reseller
    updated_date: datetime | str = record.updated_date
    creation_date: datetime | str = record.creation_date
    expiration_date: datetime | str = record.expiration_date
    ns_list: list = normalize(record.name_servers) or raw_parse_fallback(record, match='Name server', match_secondary='.', split_var=None, split_val=-1)
    status_list: list =  list(dict.fromkeys(normalize(record.status)))
    email_list: list  = normalize(record.emails) or normalize(record.registrar_email) or raw_parse_fallback(record, match="abuse|@", match_secondary="@", split_var=None, split_val=-1)   # trying different parameters using python's short circuit login, first 'email', then 'registrar_email', and then falling back to raw whois response scraping through parse_abuse() function.
    return dom_name, registrar, reseller, updated_date, creation_date, expiration_date, ns_list, status_list,  email_list

# will be added later
def ip_info() -> None:
    pass

# parsing and presenting the information
def show_whois(record, target) -> None:
    target_quircky = domain_flag(target)
    dom_name, registrar, reseller, updated_date, creation_date, expiration_date, ns_list, status_list, email_list = gather_info(record, target)
    # this handles lists of datetime objects that some modern whois servers return
    def showdates(dates: list | str) -> None:
        if isinstance(dates, list):
            for date in dates:
                dt = normalize(date)
                if dt != "0001-01-01 00:00:00":
                    print(indent, dt.replace("00:00:00+00:00", " ") if "00:00:00+00:00" in dt else dt)
        else:
            dates: str = str(dates)
            print(indent, dates.replace("00:00:00+00:00", " ") if "00:00:00+00:00" in dates else dates)
    # catching domains that do not exist but slip past 'python-whois' library's checks
    if not any((creation_date, ns_list, registrar, expiration_date, status_list)):
        colored_error(value='DOMAIN NOT FOUND', error_val='DOMAIN ERROR')
        sys.exit(1)
    # warning about quircky TLDs
    if target_quircky:
        print(mag + '[WARNING]' + red + f' This TLD (.{target.split('.')[-1]}) is known for restrictive, minimal, weird or missing responses.')
    # printing the information
    print(grn + "DOMAIN NAME:", dom_name)
    if registrar:
        print(yel + "DOMAIN REGISTRAR:", registrar)

    if reseller:
        print(cyn + "DOMAIN RESELLER:", reseller)

    if updated_date:
        print(yel + "UPDATED AT:")
        showdates(updated_date)
    if creation_date:
        print(grn + "CREATED AT:")
        showdates(creation_date)
    if expiration_date:
        print(blu + "EXPIRATION DATE:")
        showdates(expiration_date)
    # printing list of Nameservers
    if ns_list:
        print(cyn + "NAMESERVERS:")
        for nameserver in ns_list:
            print(indent, nameserver)
    # printing statuses of domain, while stripping extra (mostly useless) links to further information
    # about them.
    if status_list:
        print(yel + "DOMAIN STATUS:")
        for status in status_list:
            if status:
                st = status.split()[0]
                if "http" not in status: # for non-standard status responses  (i.e: 'Domain is registered')
                    print(indent, status)
                elif not "http" in st:
                    print(indent, st)
    # printing registrar contact and abuse reporting emails for the domain
    if email_list:
        print(blu + "E-mail addresses:")
        for email in email_list:
            print(indent, email)


def main():
    if not colorama_avaliable:
        print('[MODULE WARNING] Colorama Module is NOT installed on this system. Please Install it for a colorful YoFoo Experience.\n')
    parser = argparse.ArgumentParser(description="A minimal modern whois client")
    parser.add_argument('domain_name')
    target: str = parser.parse_args().domain_name
    print(header)
    # python-whois sometimes shows a socket error line even when the whois successfully
    # fetches the data.
    # This mostly happens on slow networks or whois servers that respond slowly. So we
    #  redirect errors to /dev/null.
    try:
        with open(os.devnull, 'w') as devnull:
            with contextlib.redirect_stderr(devnull):
                record = whois.whois(target, timeout=whois_timeout)
    except OSError:
        colored_error(value='PLEASE CHECK YOUR INTERNET CONNECTION', error_val='NETWORK ERROR')
        sys.exit(1)
    show_whois(record, target)

if __name__ == "__main__":
    try:
        main()
    except whois.exceptions.WhoisDomainNotFoundError:
        colored_error(value='DOMAIN NOT FOUND', error_val='DOMAIN ERROR')
        sys.exit(1)
    except whois.exceptions.WhoisError:
        colored_error(value='INVALID DOMAIN TLD / INVALID INPUT')
        sys.exit(1)
    except KeyboardInterrupt:
        colored_error(value='CTRL+C KEYBOARD-INTERRUPT', color=grn, error_val='EXIT')
        sys.exit(0)
    except Exception as e:
        colored_error(value=f'{e}')
        sys.exit(1)
