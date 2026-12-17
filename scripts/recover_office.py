import argparse
from office.recovery import recover_interrupted

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--confirm-office-stopped",action="store_true",required=True)
    p.parse_args()
    print(recover_interrupted())
