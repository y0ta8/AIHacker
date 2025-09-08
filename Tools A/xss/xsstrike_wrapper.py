import subprocess

def run_xsstrike(target_url, log_file="xss_results.txt"):
    """
    Run XSStrike on the target URL, show live output, and save to log_file.
    """
    cmd = ["python", "xsstrike.py", "-u", target_url]  

    try:
        with open(log_file, "w", encoding="utf-8") as f:
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True
            )
            for line in process.stdout:
                print(line, end='')  
                f.write(line)       
            process.wait()
        print(f"\n[+] XSStrike scan completed. Results saved to {log_file}")
        return True
    except Exception as e:
        print(f"[ERROR] XSStrike scan failed: {e}")
        return False

if __name__ == "__main__":
    target = "http://xss-game.appspot.com/level1/frame?query=hello"
    run_xsstrike(target)

