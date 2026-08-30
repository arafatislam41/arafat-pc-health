\# ⚡ Arafat PC Health



<p align="center">

&#x20; <b>🖥️ Windows PC Diagnostic \& Health Monitoring Tool</b>

</p>



<p align="center">

&#x20; <img src="https://img.shields.io/badge/Python-3.14%2B-3776AB?style=for-the-badge\&logo=python\&logoColor=white">

&#x20; <img src="https://img.shields.io/badge/psutil-7.2.2-3776AB?style=for-the-badge">

&#x20; <img src="https://img.shields.io/badge/Version-3.0-success?style=for-the-badge">

&#x20; <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-0078D6?style=for-the-badge">

</p>



\---



\## 🚀 Overview



\*\*Arafat PC Health\*\* is a lightweight Python-based PC diagnostic and health monitoring tool.



It collects important information about a computer's \*\*system, performance, hardware, storage, battery, network, running processes, and security status\*\*, then generates an overall \*\*PC Health Score\*\*.



The project is designed as a practical learning project for:



\* 🐍 Python programming

\* 💻 Windows system administration

\* 🖥️ Hardware monitoring

\* 📊 Performance monitoring

\* 🌐 Network diagnostics

\* 🔐 Security awareness

\* 📁 Storage monitoring

\* 📄 Automated reporting



\---



\## ✨ Features



| Feature                        | Status |

| ------------------------------ | ------ |

| 🖥️ System Information         | ✅      |

| ⚡ CPU Usage Monitoring         | ✅      |

| 🧠 RAM Usage Monitoring        | ✅      |

| 💾 Disk Usage Monitoring       | ✅      |

| 🔧 CPU \& Hardware Information  | ✅      |

| 🎮 GPU Detection               | ✅      |

| 💽 Physical Disk Detection     | ✅      |

| 📁 Logical Drive Monitoring    | ✅      |

| 🔋 Battery Information         | ✅      |

| 🌐 Network Information         | ✅      |

| 📡 Internet Connectivity Check | ✅      |

| 📶 Network Latency Check       | ✅      |

| 📊 Top CPU Processes           | ✅      |

| 🧠 Top RAM Processes           | ✅      |

| 🛡️ Windows Firewall Status    | ✅      |

| 🔐 Antivirus Detection         | ✅      |

| ❤️ Overall PC Health Score     | ✅      |

| 📄 JSON Report                 | ✅      |

| 📊 CSV Report                  | ✅      |

| ⏱️ Scan Execution Time         | ✅      |



\---



\# 🔍 What Does It Check?



\## 🖥️ 1. System Information



The tool detects basic operating system and system information:



\* Computer name

\* Operating system

\* OS release

\* CPU architecture

\* Processor information

\* CPU core count

\* Python version

\* System boot time



Example:



```text

============================================================

&#x20;                   SYSTEM INFORMATION

============================================================

Computer Name         : DESKTOP-CN3D4GC

Operating System      : Windows

OS Release            : 11

Architecture          : AMD64

Processor             : AMD64 Family 25 Model 33 Stepping 2, AuthenticAMD

CPU Cores             : 12

Python Version        : 3.14.7

Boot Time             : Sunday, August 30, 2026 8:12:51 PM

============================================================

```



\---



\# ⚡ 2. Performance Monitoring



The performance module monitors:



\* CPU usage

\* RAM usage

\* Total RAM

\* Available RAM

\* Disk usage

\* Total disk capacity

\* Free disk space



The tool automatically assigns a basic status:



```text

GOOD

WARNING

HIGH

```



Example:



```text

============================================================

&#x20;                   PERFORMANCE

============================================================

CPU Usage             : 10.5% \[GOOD]

RAM Usage             : 29.3% \[GOOD]

RAM Total             : 31.91 GB

RAM Available         : 22.56 GB

Disk Usage            : 66.7% \[GOOD]

Disk Total            : 450.00 GB

Disk Free             : 149.72 GB

============================================================

```



\---



\# 🔧 3. Hardware Detection



The hardware module detects available hardware information.



\### CPU



\* Processor model

\* Physical cores

\* Logical cores

\* Current CPU frequency

\* Maximum CPU frequency

\* CPU temperature when supported



\### GPU



\* GPU name

\* GPU driver

\* VRAM



Example:



```text

============================================================

&#x20;                   HARDWARE

============================================================

CPU                   : AMD64 Family 25 Model 33 Stepping 2, AuthenticAMD

Physical Cores        : 6

Logical Cores         : 12

CPU Frequency         : 3701 MHz

Max Frequency         : 3701 MHz

CPU Temperature       : Unavailable



GPU:

&#x20; GPU 1  : NVIDIA GeForce GTX 960

&#x20; Driver: 32.0.15.8253

&#x20; VRAM  : 4.00 GB

============================================================

```



> CPU temperature depends on hardware, operating system, drivers, and available sensor interfaces. If a sensor is unavailable, the tool reports `Unavailable` instead of failing.



\---



\# 💽 4. Storage Monitoring



The storage module checks both \*\*logical drives\*\* and \*\*physical disks\*\*.



\### Logical Drives



For each detected drive:



\* Drive letter

\* Used space

\* Total space

\* Usage percentage



Example:



```text

Logical Drives:

&#x20; C:\\    300.3/450.0 GB (66.7%)

&#x20; D:\\    222.1/250.0 GB (88.9%)

&#x20; E:\\    28.2/31.5 GB (89.6%)

```



\### Physical Disks



The tool also attempts to identify:



\* Disk model

\* HDD / SSD type

\* Disk size

\* Health status

\* Operational status



Example:



```text

Physical Disks:

&#x20; ST1000DM010-2EP102

&#x20;   Type   : HDD

&#x20;   Size   : 931.5 GB

&#x20;   Health : Healthy

&#x20;   Status : OK



&#x20; SAMSUNG MZVL2512HCJQ-00BL2

&#x20;   Type   : SSD

&#x20;   Size   : 476.9 GB

&#x20;   Health : Healthy

&#x20;   Status : OK

```



\---



\# 🔋 5. Battery Health



On laptops and supported devices, the battery module checks:



\* Battery percentage

\* Charging status

\* Power connection

\* Estimated remaining time

\* Battery health when available



Example:



```text

============================================================

&#x20;                   BATTERY HEALTH

============================================================

Battery Level         : 82.0% \[GOOD]

Status                : Charging

Power Connected       : Yes

Remaining Time        : 2h 35m

============================================================

```



For desktop computers without a battery:



```text

============================================================

&#x20;                   BATTERY HEALTH

============================================================

\[!] No battery detected. This may be a desktop PC.

============================================================

```



\---



\# 🌐 6. Network Diagnostics



The network module checks:



\* Computer name

\* Local IP address

\* Default gateway

\* DNS server

\* Internet connectivity

\* Network latency



Example:



```text

============================================================

&#x20;                   NETWORK STATUS

============================================================

Computer Name         : DESKTOP-CN3D4GC

Local IP              : 192.168.0.169

Default Gateway       : 192.168.0.1

DNS Servers           : 192.168.0.1

Internet              : Connected

Latency               : 33.5 ms

============================================================

```



\---



\# 📊 7. Process Monitoring



The process module identifies processes consuming the most resources.



\### Top CPU Processes



```text

Top CPU Usage:

&#x20; PID 0       System Idle Process            0.0%

&#x20; PID 4       System                         0.0%

&#x20; PID 188     Unknown                        0.0%

&#x20; PID 232     Registry                       0.0%

&#x20; PID 1180    smss.exe                       0.0%

```



\### Top RAM Processes



```text

Top RAM Usage:

&#x20; PID 2876    bdservicehost.exe              2.4%

&#x20; PID 3208    chrome.exe                     2.0%

&#x20; PID 6624    chrome.exe                     1.9%

&#x20; PID 13244   explorer.exe                   1.2%

&#x20; PID 23024   chrome.exe                     1.1%

```



This can help identify applications consuming unusually high CPU or RAM.



\---



\# 🛡️ 8. Security Status



The security module checks available Windows security information.



It can report:



\### Windows Firewall



\* Domain profile

\* Private profile

\* Public profile



Example:



```text

Windows Firewall:

&#x20; Domain      : ON

&#x20; Private     : ON

&#x20; Public      : ON

```



\### Antivirus



The tool attempts to identify installed antivirus providers and their status.



Example:



```text

Antivirus:

&#x20; Provider    : Windows Defender

&#x20; Provider    : Bitdefender Antivirus

&#x20; Status      : ACTIVE



Security Status:

&#x20; Overall     : PROTECTED

```



> Security information depends on what Windows exposes to the application and may vary between systems.



\---



\# ❤️ 9. PC Health Score



A major feature of Arafat PC Health is the automatic \*\*Health Score\*\*.



The score starts from:



```text

100/100

```



The tool can reduce the score based on detected conditions such as:



\* High CPU usage

\* High RAM usage

\* High disk usage

\* High CPU temperature

\* Low battery level

\* Poor battery health when available

\* No internet connectivity

\* Physical disk health problems

\* Firewall configuration problems



\### Health Levels



|  Score | Status       |

| -----: | ------------ |

| 90–100 | 🟢 EXCELLENT |

|  75–89 | 🟡 GOOD      |

|  50–74 | 🟠 WARNING   |

|   0–49 | 🔴 CRITICAL  |



Example:



```text

============================================================

&#x20;                 PC HEALTH SUMMARY

============================================================

Health Score          : 100/100

Overall Status        : EXCELLENT

============================================================

```



\---



\# 📄 10. Automatic Reports



After the health check is completed, the application automatically generates reports.



\### JSON Report



Contains structured diagnostic information suitable for:



\* Data processing

\* Future GUI development

\* APIs

\* Automation

\* Historical health tracking



Example:



```text

reports/

└── health\_2026-08-31\_00-20-00.json

```



\### CSV Report



Useful for:



\* Excel

\* Spreadsheet analysis

\* Historical comparison

\* Data collection



Example:



```text

reports/

└── health\_2026-08-31\_00-20-00.csv

```



\---



\# 📁 Project Structure



```text

arafat-pc-health/

│

├── .gitignore

├── README.md

├── requirements.txt

│

├── reports/

│   ├── health\_YYYY-MM-DD\_HH-MM-SS.json

│   └── health\_YYYY-MM-DD\_HH-MM-SS.csv

│

└── src/

&#x20;   ├── battery.py

&#x20;   ├── hardware.py

&#x20;   ├── health.py

&#x20;   ├── main.py

&#x20;   ├── network.py

&#x20;   ├── performance.py

&#x20;   ├── processes.py

&#x20;   ├── report.py

&#x20;   ├── security.py

&#x20;   ├── storage.py

&#x20;   └── system.py

```



\---



\# 🧩 Modules



| File             | Purpose                                   |

| ---------------- | ----------------------------------------- |

| `main.py`        | Main application and complete health scan |

| `system.py`      | System information                        |

| `performance.py` | CPU, RAM and disk performance             |

| `hardware.py`    | CPU and GPU information                   |

| `storage.py`     | Logical and physical storage              |

| `battery.py`     | Battery information                       |

| `network.py`     | Network diagnostics                       |

| `processes.py`   | Top CPU/RAM processes                     |

| `security.py`    | Firewall and antivirus information        |

| `health.py`      | Health evaluation logic                   |

| `report.py`      | JSON and CSV report generation            |



\---



\# 🛠️ Requirements



\* Python \*\*3.14+\*\*

\* Windows or Linux

\* `psutil`



Install dependencies:



```powershell

pip install -r requirements.txt

```



The current requirements file contains:



```text

psutil==7.2.2

```



\---



\# 🚀 Installation



Clone the repository:



```bash

git clone <YOUR-REPOSITORY-URL>

```



Enter the project directory:



```bash

cd arafat-pc-health

```



Create a virtual environment:



\### Windows PowerShell



```powershell

python -m venv .venv

```



Activate it:



```powershell

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

.\\.venv\\Scripts\\Activate.ps1

```



Install dependencies:



```powershell

pip install -r requirements.txt

```



\---



\# ▶️ Usage



Run the complete health check:



```powershell

python .\\src\\main.py

```



The application will automatically run the available diagnostic modules and generate reports.



\---



\# 🖥️ Example Full Output



```text

===================================================================

&#x20;                   ARAFAT PC HEALTH

&#x20;                        VERSION 3.0

===================================================================



============================================================

&#x20;                   SYSTEM INFORMATION

============================================================

Computer Name         : DESKTOP-CN3D4GC

Operating System      : Windows

OS Release            : 11

Architecture          : AMD64

Processor             : AMD64 Family 25 Model 33 Stepping 2, AuthenticAMD

CPU Cores             : 12

Python Version        : 3.14.7

============================================================



============================================================

&#x20;                   PERFORMANCE

============================================================

CPU Usage             : 10.5% \[GOOD]

RAM Usage             : 29.3% \[GOOD]

RAM Total             : 31.91 GB

RAM Available         : 22.56 GB

Disk Usage            : 66.7% \[GOOD]

Disk Total            : 450.00 GB

Disk Free             : 149.72 GB

============================================================



============================================================

&#x20;                   HARDWARE

============================================================

CPU                   : AMD64 Family 25 Model 33 Stepping 2, AuthenticAMD

Physical Cores        : 6

Logical Cores         : 12

CPU Frequency         : 3701 MHz

Max Frequency         : 3701 MHz



GPU:

&#x20; GPU 1  : NVIDIA GeForce GTX 960

&#x20; Driver: 32.0.15.8253

&#x20; VRAM  : 4.00 GB

============================================================



============================================================

&#x20;                   BATTERY HEALTH

============================================================

\[!] No battery detected. This may be a desktop PC.

============================================================



============================================================

&#x20;                   NETWORK STATUS

============================================================

Computer Name         : DESKTOP-CN3D4GC

Local IP              : 192.168.0.169

Default Gateway       : 192.168.0.1

DNS Servers           : 192.168.0.1

Internet              : Connected

Latency               : 33.5 ms

============================================================



============================================================

&#x20;                   SECURITY

============================================================

Windows Firewall:

&#x20; Domain      : ON

&#x20; Private     : ON

&#x20; Public      : ON



Antivirus:

&#x20; Provider    : Windows Defender

&#x20; Provider    : Bitdefender Antivirus

&#x20; Status      : ACTIVE



Security Status:

&#x20; Overall     : PROTECTED

============================================================



============================================================

&#x20;                 PC HEALTH SUMMARY

============================================================

Health Score          : 100/100

Overall Status        : EXCELLENT

============================================================



\[+] JSON report generated

\[+] CSV report generated



\[+] Health check completed successfully.

```



\---



\# 🔐 Privacy



Arafat PC Health is designed as a \*\*local diagnostic tool\*\*.



The application is intended to collect information from the computer on which it is executed and generate local reports.



Generated reports may contain system information such as:



\* Computer name

\* IP address

\* Hardware information

\* Storage information

\* Running process information

\* Security status



Do not publicly share generated reports if they contain information you consider sensitive.



\---



\# ⚠️ Limitations



Some information may not be available on every computer.



Examples include:



\* CPU temperature

\* GPU VRAM

\* Battery information

\* Antivirus status

\* Physical disk health

\* Certain Windows security information



Availability depends on:



\* Operating system

\* Hardware

\* Drivers

\* Permissions

\* Windows APIs

\* Manufacturer-specific interfaces



The tool reports unavailable information rather than treating missing sensor data as a hardware failure.



\---



\# 🧪 Development



Arafat PC Health is currently a \*\*Version 3.0\*\* project.



The project architecture is modular so additional diagnostic modules can be added without redesigning the entire application.



Possible future improvements include:



\* 📈 Historical health tracking

\* 🖥️ GUI dashboard

\* 🌡️ Better temperature monitoring

\* 🎮 Advanced GPU monitoring

\* 💾 SSD SMART information

\* 🔊 Fan speed monitoring

\* 🔋 Detailed battery health/cycle information

\* 📡 Network speed testing

\* 🔔 Health warnings

\* 📊 Graphical reports

\* 🧹 Temporary-file cleanup suggestions

\* 🚀 Startup application analysis

\* 📝 Detailed diagnostic recommendations

\* 📦 Portable executable build



\---



\# 🎯 Project Goal



The main goal of \*\*Arafat PC Health\*\* is to create a practical, lightweight and modular PC diagnostic tool while learning how Python can interact with operating-system and hardware information.



The project combines:



```text

Python

&#x20; ↓

System Information

&#x20; ↓

Performance Monitoring

&#x20; ↓

Hardware Detection

&#x20; ↓

Storage Analysis

&#x20; ↓

Battery Monitoring

&#x20; ↓

Network Diagnostics

&#x20; ↓

Process Monitoring

&#x20; ↓

Security Checks

&#x20; ↓

Health Score

&#x20; ↓

JSON / CSV Reports

```



\---



\# 👨‍💻 Author



\*\*Arafat\*\*



A Python-based PC diagnostic and monitoring project developed for learning, experimentation, and practical system administration.



\---



\# ⭐ Version



\*\*Arafat PC Health — Version 3.0\*\*



> A lightweight PC diagnostic tool built with Python and `psutil`.



