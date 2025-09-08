import sys
import subprocess

# Check arguments
if len(sys.argv) < 3:
    print("Usage: python auto_nmap.py <target_ip_or_domain> <ports>")
    print("Example: python auto_nmap.py scanme.nmap.org 22,80,443")
    sys.exit(1)

target = sys.argv[1]
ports = sys.argv[2]  # Example: "22,80,443" or "1-1000"

# Create output filename based on target
output_file = f"scan_{target.replace('.', '_').replace(':','_')}.txt"

# Build Nmap command
command = ["nmap", "-sV", "-p", ports, target, "-oN", output_file]

print(f"Running command: {' '.join(command)}")

# Run the command
subprocess.run(command)

print(f"Scan finished! Results saved in {output_file}")
