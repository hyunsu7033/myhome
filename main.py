import sys
import platform

def main():
    print("=========================================")
    print("Python Development Environment Setup Success!")
    print("=========================================")
    print(f"Python Version: {sys.version}")
    print(f"Platform: {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Executable Path: {sys.executable}")
    print("=========================================")
    print("You can now successfully develop Python programs.")

if __name__ == "__main__":
    main()
