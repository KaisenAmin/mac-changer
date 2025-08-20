import os 
import argparse 
import subprocess 


def change_mac_address(interface: str, mac_address: str) -> bool:    
    try:
        subprocess.run(["sudo", "ifconfig", interface, "down"], check=True)
        result = subprocess.run(["sudo", "ifconfig", interface, "hw", "ether", mac_address], capture_output=True, check=True)
        subprocess.run(["sudo", "ifconfig", interface, "up"])
        
        print(f"Result is {result}")
        return True 
        
    except subprocess.CalledProcessError as cpe:
        print(f"Command Error -> {cpe}")
    except Exception as e:
        print(f"Unknow Kind of Errro -> {e}")
    
    return False 



if __name__ == "__main__":
    os.system("clear")

    args = argparse.ArgumentParser(description="This tool change mac address in Linux by ifconfig")
    args.add_argument("--interface", "-i", type=str, help="this flag set interface of network", required=True)
    args.add_argument("--mac", "-m", type=str, help="this flag set new mac address", required=True)

    pars = args.parse_args()

    print("=" * 30)
    print(f"Interface is {pars.interface}")
    print(f"Mac address is {pars.mac}")
    print("=" * 30)


    result_mac_change: bool = change_mac_address(pars.interface, pars.mac)

    if result_mac_change:
        print("Change Mac Address Successfully")
    else:
        print("What the Fuck is this")

        