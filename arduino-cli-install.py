import os
import platform
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

def install_arduino_cli(version):
    system = platform.system()

    if system == "Linux" or system == "Darwin":
        # Linux or macOS installation
        try:
            print(f"Installing arduino-cli version {version} on {system}...")
            # Choose package os name
            if system == "Linux":
                os_name = "Linux"
            elif system == "Darwin":
                os_name = "macOS"

            subprocess.run([
                "curl", "-fsSL", f"https://downloads.arduino.cc/arduino-cli/arduino-cli_{version}_{os_name}_64bit.tar.gz",
                "-o", "arduino-cli.tar.gz"
            ], check=True)
            subprocess.run(["tar", "-xzf", "arduino-cli.tar.gz"], check=True)
            subprocess.run(["sudo", "mv", "arduino-cli", "/usr/local/bin/"], check=True)
            subprocess.run(["rm", "arduino-cli.tar.gz"], check=True)
            print("arduino-cli installed successfully!")
        except subprocess.CalledProcessError as e:
            print(f"Error during installation: {e}")
            sys.exit(1)

    elif system == "Windows":
        # Windows installation
        print(f"Installing arduino-cli version {version} on Windows...")
        url = f"https://downloads.arduino.cc/arduino-cli/arduino-cli_{version}_Windows_64bit.zip"
        destination = os.path.join(os.environ["SystemRoot"], "System32", "arduino-cli.exe")

        with tempfile.TemporaryDirectory() as temp_dir:
            archive_path = os.path.join(temp_dir, "arduino-cli.zip")
            urllib.request.urlretrieve(url, archive_path)

            with zipfile.ZipFile(archive_path) as archive:
                try:
                    executable = archive.open("arduino-cli.exe")
                except KeyError:
                    raise FileNotFoundError("arduino-cli.exe is missing from the downloaded archive")

                with executable, open(destination, "wb") as installed:
                    shutil.copyfileobj(executable, installed)

        print("arduino-cli installed successfully!")

    else:
        print(f"Unsupported operating system: {system}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python arduino-cli-install.py <version>")
        sys.exit(1)

    version = sys.argv[1]
    install_arduino_cli(version)