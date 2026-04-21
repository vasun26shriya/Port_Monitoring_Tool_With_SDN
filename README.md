#  Port Status Monitoring Tool using SDN

##  Project Overview
This project implements a **Port Status Monitoring Tool** using **Software Defined Networking (SDN)**.

It detects and logs:
- Port UP events
- Port DOWN events
- Real-time network changes

The system uses:
- **Mininet** for network simulation
- **POX Controller** for centralized control
- **OpenFlow protocol** for communication

---

##  Key Concepts Used
- Software Defined Networking (SDN)
- OpenFlow Protocol
- Control Plane & Data Plane separation
- Packet Switching
- Event-driven network monitoring

---

##  Architecture

+---------------------+
| POX Controller |
| (Control Plane) |
+----------+----------+
|
OpenFlow Protocol
|
+----------+----------+
| Open vSwitch |
| (Data Plane) |
+----------+----------+
|
Hosts (h1, h2, h3)

---


---

##  Tools Used

| Tool | Purpose |
|------|--------|
| Mininet | Network simulation |
| POX | SDN Controller |
| OpenFlow | Communication protocol |
| Python | Controller logic |

---

##  How to Run

### 1️. Start POX Controller
```bash
cd ~/pox
./pox.py port_monitor
```

---

### 2. Start Mininet
```bash
sudo mn --topo single,3 --controller remote
```

---

### 3. Test Network
```bash
pingall
link s1 h1 down
link s1 h2 up
```

---

## CODE AND OUTPUT SCREENSHOTTS
1. Terminal 1(pox controller)


   <img width="905" height="456" alt="1" src="https://github.com/user-attachments/assets/48208f43-adc5-4b80-8913-c4c04f09c20d" />

2. Terminal 2(Mininet)


   <img width="918" height="664" alt="2" src="https://github.com/user-attachments/assets/6ab4cd97-b676-483c-b04f-57480a14e315" />


 ----

## Features
1- Real-time port monitoring
2-ALert generation for port status changes
3-Centralized control usind SDN
4- Simple and efficient implementation

----

## Expected Output
```
🚨 ALERT: Port 1 is DOWN 🚨
🚨 ALERT: Port 1 is UP 🚨
```

 ----

## Important File(port_monitor.py)
Main controller file:
```
##  port_monitor.py
```python
from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

def _handle_ConnectionUp(event):
    log.info("Switch connected")

def _handle_PortStatus(event):
    port = event.ofp.desc.port_no
    state = event.ofp.desc.state

    if state & of.OFPPS_LINK_DOWN:
        log.error(f"🚨 ALERT: Port {port} is DOWN 🚨")
    else:
        log.error(f"🚨 ALERT: Port {port} is UP 🚨")

def _handle_PacketIn(event):
    packet = event.parsed

    if not packet.parsed:
        return

    msg = of.ofp_packet_out()
    msg.data = event.ofp.data
    msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))

    event.connection.send(msg)

def launch():
    log.info("Port Monitoring Controller Started")
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
    core.openflow.addListenerByName("PortStatus", _handle_PortStatus)
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
 
  


   


