import whois, os, argparse


parser = argparse.ArgumentParser(description="A minimal modern whois client")
parser.add_argument('domain_name')
target = parser.parse_args().domain_name


os.system('clear')
# domain name
target =  url
record = whois.whois(target)

def normalize(value):
    if isinstance(value, str):
        return [value]
    elif value is None:
        return ["None"]
    else:
        return value


def basic_info(record):
    dom_name  = record.domain_name
    registrar = record.registrar
    reseller  = record.reseller
    updated_date = record.updated_date
    creation_date = record.creation_date
    expiration_date = record.expiration_date
    ns_list = normalize(record.name_servers)
    status_list = normalize(record.status)
    email_list  = normalize(record.emails)
    return dom_name, registrar, reseller, updated_date, creation_date, expiration_date, ns_list, status_list, email_list

def ip_info():
    pass

def main():
    dom_name, registrar, reseller, updated_date, creation_date, expiration_date, ns_list, status_list, email_list = basic_info(record)
    print("Name:", dom_name)
    print("Registrar:", registrar)
    if reseller != "null" and reseller is not None:
        print("Reseller:", reseller)
    print("UPDATED AT:", updated_date)
    print("CREATED AT:", creation_date)
    print("WILL EXPIRE:", expiration_date)
    if ns_list:
        print("Nameservers:")
        for nameserver in ns_list:
            print("    ", nameserver)
    if status_list:
        print("Domain statuses:")
        for status in status_list:
            print("    ", status.split(" ")[0])
    if email_list:
        print("Registrar Emails:")
        for email in email_list:
            print("    ", email)
main()
