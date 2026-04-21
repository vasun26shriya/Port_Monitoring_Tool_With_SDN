echo " Cleaning previous Mininet setup..."
sudo mn -c

echo " Starting POX Controller..."
cd ~/pox  exit
gnome-terminal -- bash -c "./pox.py port_monitor; exec bash"

sleep 3

echo " Starting Mininet..."
sudo mn --topo single,3 --controller remote

echo " Project execution completed"