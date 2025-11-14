import socket
import threading
import json
import time

HOST = '127.0.0.1'
PORT = 12345
waiting_queue = []
lock = threading.Lock()


