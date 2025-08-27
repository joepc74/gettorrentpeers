import sys
import tkinter as tk
from tkinter.filedialog import askopenfilenames
import torrent,tracker

tk.Tk().withdraw() # part of the import if you are not using other tkinter functions

fn = askopenfilenames(filetypes=[("torrent files","*.torrent")]) # show an "Open" dialog box and return the path to the selected file
#print("user chose", fn)

ips=set()
for f in fn:
    print("File:",f)
    torrent_obj=torrent.Torrent()
    torrent_obj.load_from_path(f,inicializafiles=False)

    tracker_obj=tracker.Tracker(torrent_obj)
    print("Trackers:",torrent_obj.announce_list)
    tracker_obj.get_peers_from_trackers(tryconnect=False)
    # print("IPS:",tracker_obj.dict_sock_addr.keys())
    ips.update(tracker_obj.dict_sock_addr.keys())

print("-"*20)
print('\r\n'.join(ips))