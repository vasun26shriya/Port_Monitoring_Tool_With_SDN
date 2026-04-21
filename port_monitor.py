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