import logging, sys, time
import tkinter as tk
from tkinter.filedialog import askopenfilenames
import torrent,tracker
import pyperclip

if '--info' in sys.argv:
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

tk.Tk().withdraw()
fn = askopenfilenames(filetypes=[("torrent files","*.torrent")])
#logging.debug("User chose", fn)

ips=set()
for f in fn:
    logging.info(f"File: {f}")
    torrent_obj=torrent.Torrent()
    torrent_obj.load_from_path(f,inicializafiles=False)

    tracker_obj=tracker.Tracker(torrent_obj)
    logging.info("Trackers: {torrent_obj.announce_list}")
    tracker_obj.get_peers_from_trackers(tryconnect=False)
    # logging.info("IPS:",tracker_obj.dict_sock_addr.keys())
    ips.update(tracker_obj.dict_sock_addr.keys())
    if len(fn)!=1:
        time.sleep(60) # esperar 1 minuto

print('\r\n'.join(ips))
pyperclip.copy('\r\n'.join(ips))
logging.info(f"Copied {len(ips)} IPs to clipboard")
