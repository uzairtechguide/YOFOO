
################################################################
# YOFOO — A MINIMAL MODERN DOMAIN INFORMATION TOOL             #
# IN THE NAME OF ALLAH, THE MOST GRACIOUS, THE MOST MERCIFUL.  #
################################################################

import whois, os, argparse, re
from datetime import datetime

indent = "    "

parser = argparse.ArgumentParser(description="A minimal modern whois client")
parser.add_argument('domain_name')
target = parser.parse_args().domain_name


os.system('clear')

record = whois.whois(target)

# function to normalize different kinds of date and string values
def normalize(value):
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

# parsing abuse emails and overall registrar emails, this function is needed to compensate for limited data that python-whois provides by default
# record.text is where the raw whois response is stored in string/text form
def parse_abuse():
    for line in record.text.splitlines():
        result = re.search("abuse|@", line, re.IGNORECASE)
        if result:
            abuseemail = line.split()[-1]
            return [abuseemail]
    return []

# gathering information from whois response
def gather_info(record):
    dom_name  = record.domain_name
    registrar = record.registrar
    reseller  = record.reseller
    updated_date = record.updated_date
    creation_date = record.creation_date
    expiration_date = record.expiration_date
    ns_list = normalize(record.name_servers)
    status_list = normalize(record.status)
    email_list  = normalize(record.emails) or normalize(record.registrar_email) or parse_abuse()   # trying different parameters using python's short circuit login, first 'email', then 'registrar_email', and then falling back to raw whois response sceaping throgh parse_abuse() function.
    return dom_name, registrar, reseller, updated_date, creation_date, expiration_date, ns_list, status_list,  email_list

def ip_info():
    pass

# parsing and presenting the information
def show_whois():
    dom_name, registrar, reseller, updated_date, creation_date, expiration_date, ns_list, status_list, email_list = gather_info(record)
    # this handles lists of datetime objects that some modern whois servers return
    def showdates(dates):
        if isinstance(dates, list):
            for date in dates:
                if normalize(date) != "0001-01-01 00:00:00":
                    print(indent, normalize(date))
        else:
            print(indent, dates)
    # printing the information
    print("Name:", dom_name)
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
        print("WILL EXPIRE:")
        showdates(expiration_date)
    # printing list of Nameservers
    if ns_list:
        print("Nameservers:")
        for nameserver in ns_list:
            print(indent, nameserver)
    # printing statuses of domain, while stripping extra (mostly useless) links to further information about them, and stripping stray 'client' that somehow appears sometimes in outputs
    if status_list:
        print("Domain statuses:")
        for status in status_list:
            st = status.split(" ")[0]
            if not "http" in st and st != 'client':
                print(indent, st)
    # printing registrar contact and abuse reporting emails for the domain
    if email_list:
        print("Registrar Emails:")
        for email in email_list:
            print(indent, email)

show_whois()
