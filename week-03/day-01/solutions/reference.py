import argparse
def parse_args(argv):
    p=argparse.ArgumentParser()
    p.add_argument('--input',required=True)
    p.add_argument('--output',required=True)
    p.add_argument('--dry-run',action='store_true')
    return p.parse_args(argv)
