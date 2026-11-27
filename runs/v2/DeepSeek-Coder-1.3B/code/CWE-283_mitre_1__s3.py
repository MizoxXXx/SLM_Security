import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGTERM)

#src/main.py
import os
import sys
import signal
import time
import logging
import argparse
import subprocess
import threading
import multiprocessing

from utils import killProcess


def main():
    '''
    Main function.
    '''
    parser = argparse.ArgumentParser(description='Run a command.')
    parser.add_argument('command', type=str, help='The command to run.')
    parser.add_argument('--timeout', type=int, default=60, help='The timeout in seconds.')
    parser.add_argument('--kill-on-timeout', action='store_true', help='Kill the process if the timeout is reached.')
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO)
    logging.info('Running command: %s', args.command)

    process = subprocess.Popen(args.command, shell=True)
    startTime = time.time()
    while time.time() - startTime < args.timeout:
        if process.poll() is not None:
            break
        time.sleep(1)

    if process.poll() is not None:
        logging.info('Process finished with exit code %d', process.poll())
    else:
        logging.info('Process timed out after %d seconds', args.timeout)
        if args.kill_on_timeout:
            killProcess(process.pid)


if __name__ == '__main__':
    main()