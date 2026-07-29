from datetime import datetime
import risk_analysis


def combine():

    now = datetime.now()

    with open("reports/final_report.txt", "w") as final:

        final.write("=" * 70 + "\n")
        final.write("CYBERRECON FINAL SECURITY REPORT\n")
        final.write("=" * 70 + "\n\n")

        final.write(
            f"Generated : {now.strftime('%d-%m-%Y %H:%M:%S')}\n\n"
        )

        final.write(
            f"Overall Risk : {risk_analysis.analyze()}\n\n"
        )

        final.write("Project : CyberRecon Security Assessment Tool\n")
        final.write("Developer : MCA Final Year Student\n")
        final.write("Modules : Nmap | WHOIS | Nikto\n\n")

        reports = [
            "reports/nmap_report.txt",
            "reports/whois_report.txt",
            "reports/nikto_report.txt"
        ]

        for report in reports:

            final.write("=" * 70 + "\n")
            final.write(report + "\n")
            final.write("=" * 70 + "\n\n")

            try:

                with open(report, "r") as file:

                    final.write(file.read())

            except FileNotFoundError:

                final.write("Report Not Found")

            final.write("\n\n")
