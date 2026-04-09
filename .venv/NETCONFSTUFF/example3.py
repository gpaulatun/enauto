from ncclient import manager
from xml.dom import minidom

my_device= {"host": "devnetsandboxiosxec8k.cisco.com",
    "port": "830",
    "timeout" : 30,
    "username": "gpaulatun",
    "password": "c7_H_qtmOM03B",
    "hostkey_verify": False
}

with manager.connect(**my_device) as connection:
   result =  connection.get_config(source="running").xml
   print(minidom.parseString(result).toprettyxml())