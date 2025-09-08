import subprocess
from pathlib import Path

# ---------------- CONFIG ----------------
target_url = "http://xss-game.appspot.com/level1/frame?query=hello"
log_file = Path(r"C:\Users\HP\Desktop\AiHacker\Tools A\xss\xss_results.txt")

# ---------------- FUNCTION ----------------
def run_xsstrike_fast(url, output_file):
    """
    Run XSStrike in a fast, single-URL mode and save output to a file.
    """
    cmd = [
        "python",  
        "xsstrike.py",
        "-u", url,
        "--skip-dom",   
        "--level", "1", 
        "--threads", "2" 
    ]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        output_file.write_text(result.stdout, encoding="utf-8")
        print(f"[+] Scan completed. Results saved to {output_file}")
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] XSStrike scan failed: {e}")

# ---------------- RUN ----------------
if __name__ == "__main__":
    run_xsstrike_fast(target_url, log_file)
