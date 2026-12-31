################################################################
# YOFOO — A MINIMAL MODERN DOMAIN INFORMATION TOOL             #
# IN THE NAME OF ALLAH, THE MOST GRACIOUS, THE MOST MERCIFUL.  #
################################################################

import whois
import os
import argparse
import re
import socket
import contextlib
import sys
from datetime import datetime

version: str = '0.5.1'
header: str = (
    '——————————————————————————————————————————————————————\n'
    f'\033[96mYOFOO\033[0m — '
    f'\033[97mA MINIMAL MODERN DOMAIN INFO TOOL\033[0m '
    f'\033[93m-- V{version}\033[0m'
    '\n——————————————————————————————————————————————————————'
)

indent: str = "    "
whois_timeout: int =  20


def domain_flag(target):
    target_quircky = False
    tld = target.split('.')[-1]
    # TLDs known for restrictive, minimal or missing responses.
    quircky_tlds = [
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
        "me",
        "cn",
        "ru",
        "it",
        "il",
        "jp"
  ]
    if tld in quircky_tlds:
        target_quircky = True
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
# to compensate for limited data that python-whois provides by default
# record.text is where the raw whois response is stored in string/text form
def raw_parse_fallback(record, match, match_secondary, split_var, split_val) -> list:
    output: list = []
    for line in record.text.splitlines():
        result = re.search(match, line, re.IGNORECASE)
        if result:
            output_item = line.split(split_var)[split_val]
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
    status_list: list =  normalize(record.status)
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
 #
 #   if not(creation_date and ns_list):
 #       print(f'[DEBUG] NAME:{dom_name}\nREGISTRAR:{registrar}\nCREATIONDATE: {creation_date}\nNS_list:{ns_list}\n [ERROR] DOMAIN NOT FOUND. PLEASE CHECK YOUR INPUT.')
 #       sys.exit(1)
    # warning about quircky TLDs
    if target_quircky:
        print(f'[WARNING] This TLD (.{target.split('.')[-1]}) is known for restrictive, minimal, weird or missing responses.')
    # printing the information
    print("Name:", dom_name)
    if registrar:
        print("Registrar:", registrar)

    if reseller:
        print("Reseller:", reseller)

    if updated_date:
        print("UPDATED AT:")
        showdates(updated_date)
    if creation_date:
        print("CREATED AT:")
        showdates(creation_date)
    if expiration_date:
        print("EXPIRATION DATE:")
        showdates(expiration_date)
    # printing list of Nameservers
    if ns_list:
        print("Nameservers:")
        for nameserver in ns_list:
            print(indent, nameserver)
    # printing statuses of domain, while stripping extra (mostly useless) links to further information
    # about them.
    if status_list:
        print("Domain status:")
        for status in status_list:
            if status:
                st = status.split()[0]
                if "http" not in status: # for non-standard status responses  (i.e: 'Domain is registered')
                    print(indent, status)
                elif not "http" in st:
                    print(indent, st)
    # printing registrar contact and abuse reporting emails for the domain
    if email_list:
        print("E-mail addresses:")
        for email in email_list:
            print(indent, email)

def main():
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
    except OSError as e:
        print(f'[NETWORK ERROR] PLEASE CHECK YOUR INTERNET CONNECTION')
        sys.exit(1)
    show_whois(record, target)

if __name__ == "__main__":
    try:
        main()
    except whois.exceptions.WhoisDomainNotFoundError:
        print('[ERROR] DOMAIN NOT FOUND.')
        sys.exit(1)
    except whois.exceptions.WhoisError:
        print('[ERROR] INVALID DOMAIN TLD / INVALID INPUT')
        sys.exit(1)
    except KeyboardInterrupt:
        print('[EXIT] CTRL+C KEYBOARD INTERRUPT')
        sys.exit(0)
    except Exception as e:
        print(f'[ERROR] {e}')
        sys.exit(1)
