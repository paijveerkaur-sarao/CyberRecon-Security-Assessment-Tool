import banner
import logger
import scanner
import whoislookup
import combine_reports
import pdf_report

from modules import nikto_scan

banner.show_banner()

logger.write_log("Program Started")

target = input("Enter Target IP Address or Domain: ")

nmap_status = "Completed"
whois_status = "Completed"
nikto_status = "Completed"

try:
    scanner.start_scan(target)
    logger.write_log("Nmap Scan Completed")
except Exception as e:
    nmap_status = "Failed"
    print("\nNmap Scan Failed")
    print(e)

try:
    whoislookup.get_whois(target)
    logger.write_log("WHOIS Lookup Completed")
except Exception as e:
    whois_status = "Failed"
    print("\nWHOIS Lookup Failed")
    print(e)

try:
    nikto_scan.run_nikto(target)
    logger.write_log("Nikto Scan Completed")
except Exception as e:
    nikto_status = "Failed"
    print("\nNikto Scan Failed")
    print(e)

combine_reports.combine()
pdf_report.generate_pdf()

logger.write_log("Reports Generated")

print("\n")
print("=" * 60)
print("SCAN SUMMARY")
print("=" * 60)
print("Target :", target)
print("Nmap :", nmap_status)
print("WHOIS :", whois_status)
print("Nikto :", nikto_status)
print("Reports Generated :")
print("1. Nmap Report")
print("2. WHOIS Report")
print("3. Nikto Report")
print("4. Final Report")
print("5. PDF Report")
print("Status : SUCCESS")
print("=" * 60)

logger.write_log("Security Assessment Completed")

print("\nProject Finished Successfully.")
