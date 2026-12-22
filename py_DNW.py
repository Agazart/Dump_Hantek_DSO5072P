#!/usr/bin/env python3
"""Send a file to a Samsung S3C U-Boot waiting for DNW.  Usage: python3 dnw_send.py FILE"""
import struct, sys
import usb.core, usb.util

IDS = [(0x04E8, 0x1234), (0x5345, 0x1234)]  # usual Samsung / S3C DNW IDs
LOAD_ADDR = 0xC0000000                      # S3C2416 RAM start

def packet(data):
    # address, total length (data + 10), data, 16-bit sum of the data bytes
    return (struct.pack("<II", LOAD_ADDR, len(data) + 10) + data
            + struct.pack("<H", sum(data) & 0xFFFF))

def main():
    data = open(sys.argv[1], "rb").read()
    for vid, pid in IDS:
        dev = usb.core.find(idVendor=vid, idProduct=pid)
        if dev is not None:
            break
    else:
        seen = ["%04x:%04x" % (d.idVendor, d.idProduct) for d in usb.core.find(find_all=True)]
        sys.exit("DNW device not found. USB devices seen: %s" % seen)

    dev.set_configuration()
    intf = dev.get_active_configuration()[(0, 0)]
    ep = usb.util.find_descriptor(intf, custom_match=lambda e:
        usb.util.endpoint_direction(e.bEndpointAddress) == usb.util.ENDPOINT_OUT
        and usb.util.endpoint_type(e.bmAttributes) == usb.util.ENDPOINT_TYPE_BULK)
    if ep is None:
        sys.exit("No bulk OUT endpoint found")

    buf = packet(data)
    for i in range(0, len(buf), 16384):
        chunk = buf[i:i + 16384]
        if ep.write(chunk, timeout=5000) != len(chunk):
            sys.exit("\nShort write, transfer failed")
        print("\r%d%%" % ((i + len(chunk)) * 100 // len(buf)), end="", flush=True)
    print("\nSent %d bytes of data" % len(data))

if __name__ == "__main__":
    main()