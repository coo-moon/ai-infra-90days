import sys
import logging
from .cmd import execute_command

from .argparser import get_args

if __name__ == '__main__':
    try:
        args = get_args()
        execute_command(args)
    except FileNotFoundError as e:
        logging.error('Csv File Not Found')
        exit(-1)

