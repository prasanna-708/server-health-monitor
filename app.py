
import streamlit as st
import psutil
import platform
from datetime import datetime

st.set_page_config(
    page_title="Server Health Monitor",
    page_icon="🖥️",
    layout="wide"
)

st.title("🖥️ Server Health Monitoring Dashboard")
st.write("Real-time Ubuntu Server Monitoring")

# Collect server information
cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage("/")
uptime = (datetime.now().timestamp() - psutil.boot_time()) / 3600

# Server information
st.subheader("Server Information")
st.write("Hostname:", platform.node())
st.write("Operating System:", platform.system())
st.write("Last Updated:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# Display metrics
st.subheader("Server Resource Utilization")

col1, col2, col3 = st.columns(3)

col1.metric("CPU Usage", f"{cpu}%")
col2.metric("Memory Usage", f"{memory.percent}%")
col3.metric("Disk Usage", f"{disk.percent}%")

# Progress bars
st.subheader("Resource Usage Details")

st.write("CPU Utilization")
st.progress(int(cpu))

st.write("Memory Utilization")
st.progress(int(memory.percent))

st.write("Disk Utilization")
st.progress(int(disk.percent))

# Alerts
st.subheader("Server Alerts")

if cpu > 80:
    st.error("High CPU Usage Detected!")
else:
    st.success("CPU Usage Normal")

if memory.percent > 80:
    st.error("High Memory Usage Detected!")
else:
    st.success("Memory Usage Normal")

if disk.percent > 80:
    st.error("Low Disk Space Warning!")
else:
    st.success("Disk Usage Normal")

st.metric("Server Uptime", f"{uptime:.2f} Hours")

st.caption("Server Health Monitoring Project | Built with Python and Streamlit")
