import whois
from datetime import datetime


def get_whois(domain):

    print("\n==============================")
    print("Running WHOIS Lookup")
    print("==============================")

    current = datetime.now()

    try:

        info = whois.whois(domain)

        print(info)

        with open("reports/whois_report.txt", "w") as file:

            file.write("=" * 60 + "\n")
            file.write("CyberRecon Security Assessment Report\n")
            file.write("=" * 60 + "\n\n")

            file.write(f"Date : {current.strftime('%d-%m-%Y')}\n")
            file.write(f"Time : {current.strftime('%H:%M:%S')}\n")
            file.write(f"Target : {domain}\n\n")

            file.write("=" * 60 + "\n")
            file.write("WHOIS REPORT\n")
            file.write("=" * 60 + "\n\n")

            file.write(str(info))

        print("\nWHOIS report saved successfully.")

    except Exception as e:

        print("\nWHOIS Lookup Failed")
        print(e)

        with open("reports/whois_report.txt", "w") as file:

            file.write("=" * 60 + "\n")
            file.write("CyberRecon Security Assessment Report\n")
            file.write("=" * 60 + "\n\n")

            file.write(f"Date : {current.strftime('%d-%m-%Y')}\n")
            file.write(f"Time : {current.strftime('%H:%M:%S')}\n")
            file.write(f"Target : {domain}\n\n")

            file.write("=" * 60 + "\n")
            file.write("WHOIS FAILED\n")
            file.write("=" * 60 + "\n\n")

            file.write(str(e))

            
