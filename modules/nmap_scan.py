import subprocess

def run_nmap(target):

    print("\nRunning Nmap Scan...\n")

    result = subprocess.run(
        ["nmap","-sV","-Pn",target],
        capture_output=True,
        text=True
    )

    print(result.stdout)

    with open("reports/nmap_report.txt","w") as file:
        file.write(result.stdout)

    print("Nmap report saved successfully.")

progress["value"] =  100
root.update()
