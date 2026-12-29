import whois, os, argparse, re
from datetime import datetime

indent = "    "

parser = argparse.ArgumentParser(description="A minimal modern whois client")
parser.add_argument('domain_name')
target = parser.parse_args().domain_name


os.system('clear')
# domain name

record = whois.whois(target)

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


def parse_abuse():
    for line in record.text.splitlines():
        result = re.search("abuse|@", line, re.IGNORECASE)
        if result:
            abuseemail = line.split(" ")[-1]
#            print(abuseemail)
            return [abuseemail]
    return []



def basic_info(record):
    dom_name  = record.domain_name
    registrar = record.registrar
    reseller  = record.reseller
    updated_date = record.updated_date
    creation_date = record.creation_date
    expiration_date = record.expiration_date
    ns_list = normalize(record.name_servers)
    status_list = normalize(record.status)
    email_list  = normalize(record.emails) or normalize(record.registrar_email) or parse_abuse()
    return dom_name, registrar, reseller, updated_date, creation_date, expiration_date, ns_list, status_list, email_list

def ip_info():
    pass

def main():
    dom_name, registrar, reseller, updated_date, creation_date, expiration_date, ns_list, status_list, email_list = basic_info(record)
    print("Name:", dom_name)
    print("Registrar:", registrar)

    if reseller  and reseller is not None:
        print("Reseller:", reseller)

    if updated_date:
        print("UPDATED AT:")
        if isinstance(updated_date, list):
            for date in updated_date:
                if normalize(date) != "0001-01-01 00:00:00":
                    print(indent, normalize(date))
        else:
            print(indent, updated_date)

    if creation_date:
        print("CREATED AT:")
        if isinstance(creation_date, list):
            for date in creation_date:
                if normalize(date) != "0001-01-01 00:00:00":
                    print(indent, normalize(date))
        else:
            print(indent, creation_date)
    if expiration_date:
        print("WILL EXPIRE:")
        if isinstance(expiration_date, list):
            if normalize(date) != "0001-01-01 00:00:00":
                print(indent, normalize(date))
        else:
            print(indent, expiration_date)

    if ns_list:
        print("Nameservers:")
        for nameserver in ns_list:
            print(indent, nameserver)

    if status_list:
        print("Domain statuses:")
        for status in status_list:
            if not "http" in status.split(" ")[0]:
                print(indent, status.split(" ")[0])

    if email_list:
        print("Registrar Emails:")
        for email in email_list:
            print(indent, email)

main()
