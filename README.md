<!-- ====================================================== --><!--                     YOFOO README                     --><!-- ====================================================== --><p align="center">
  <img src="assets/yofoo-logo.svg" width="105" alt="YOFOO Logo">
</p><h1 align="center">YOFOO</h1><h3 align="center">A Minimal Modern Domain Information Tool</h3><p align="center">
  <strong>Domain intelligence. Simplified.</strong>
</p><p align="center">
  A lightweight Python-powered WHOIS command-line utility<br>
  designed to make domain registration information accessible and readable.
</p><p align="center">
  <a href="https://github.com/uzairtechguide/YOFOO">
    <img src="https://img.shields.io/badge/PROJECT-YOFOO-00D9FF?style=for-the-badge&labelColor=101827" alt="YOFOO">
  </a>
  <img src="https://img.shields.io/badge/VERSION-0.4.7-8B5CF6?style=for-the-badge&labelColor=101827" alt="Version">
  <img src="https://img.shields.io/badge/PYTHON-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=101827" alt="Python">
  <img src="https://img.shields.io/badge/PLATFORM-CLI-FF8A4C?style=for-the-badge&labelColor=101827" alt="CLI">
</p><p align="center">
  <a href="#-overview">Overview</a> •
  <a href="#-capabilities">Capabilities</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-under-the-hood">Architecture</a> •
  <a href="#-roadmap">Roadmap</a>
</p><br><p align="center">
  <img src="assets/terminal-preview.svg" width="95%" alt="YOFOO terminal interface preview">
</p><br>---

◈ THE IDEA

Domain information without the unnecessary complexity.

WHOIS data can be messy. Different servers return different fields, dates, contact information and registration statuses.

YOFOO takes that raw information and turns it into an organized terminal report.

Built with Python, YOFOO focuses on three things:

<table>
<tr>
<td align="center" width="33%">
  <h2>⚡</h2>
  <strong>LIGHTWEIGHT</strong><br>
  <sub>A straightforward Python CLI.</sub>
</td>
<td align="center" width="33%">
  <h2>◈</h2>
  <strong>INFORMATIVE</strong><br>
  <sub>Useful domain registration details.</sub>
</td>
<td align="center" width="33%">
  <h2>⌘</h2>
  <strong>SIMPLE</strong><br>
  <sub>One command to get started.</sub>
</td>
</tr>
</table>---

◈ CAPABILITIES

What YOFOO brings to your terminal

<table>
<tr>
<td width="50%" valign="top">🔎 WHOIS LOOKUP

Retrieve publicly available domain registration information.

🏢 REGISTRAR DETAILS

Identify registrar and reseller information when available.

📅 DATE INFORMATION

Display domain creation, update and expiration dates.

🌐 NAMESERVERS

Extract and display associated nameservers.

</td>
<td width="50%" valign="top">🛡️ DOMAIN STATUS

Present available domain status codes.

📧 EMAIL EXTRACTION

Retrieve contact emails with fallback parsing from raw WHOIS responses.

⏱️ TIMEOUT CONTROL

Configure the timeout for WHOIS requests.

⚠️ ERROR HANDLING

Handle lookup failures and invalid input more gracefully.

</td>
</tr>
</table><sub>Additional capabilities and integrations are planned for future releases.</sub>

---

◈ QUICK START

Get YOFOO running in minutes.

01 — Clone the repository

git clone https://github.com/uzairtechguide/YOFOO.git

02 — Enter the directory

cd YOFOO

03 — Install the dependency

pip install python-whois

04 — Run your first lookup

python yofoo.py example.com

<br>Command syntax

python yofoo.py <domain_name>

Try it with other domains

python yofoo.py google.com
python yofoo.py bbc.com
python yofoo.py github.com

<p align="center">
  <sub>No interactive prompts. No complicated setup. Just run it.</sub>
</p>---

◈ SEE IT IN ACTION

A look at the information YOFOO can retrieve

$ python yofoo.py bbc.com

——————————————————————————————————————————————————————
YOFOO — A MINIMAL MODERN DOMAIN INFO TOOL -- V0.4.7
——————————————————————————————————————————————————————

Name: BBC.COM
Registrar: TUCOWS.COM, CO.
Reseller: British Broadcasting Corporation

UPDATED AT:
    2021-07-06 15:03:44
    2026-11-18 13:40:57

CREATED AT:
    1989-07-15 04:00:00

EXPIRATION DATE:
    2030-07-14 04:00:00

Nameservers:
    DDNS0.BBC.CO.UK
    DDNS0.BBC.COM
    DDNS1.BBC.CO.UK
    DDNS1.BBC.COM

Domain status:
    clientTransferProhibited
    clientUpdateProhibited
    serverDeleteProhibited
    serverTransferProhibited

E-mail addresses:
    domainabuse@tucows.com
    hostmaster@bbc.co.uk

<p align="center">
  <sub>Sample output. WHOIS responses differ between domains and providers.</sub>
</p>---

◈ UNDER THE HOOD

From a domain name to organized information.

YOFOO uses the "python-whois" library to retrieve WHOIS information and processes the returned data before presenting it.

<p align="center">
  <img src="assets/yofoo-flow.svg" width="90%" alt="YOFOO processing architecture">
</p>Built around inconsistent data

WHOIS responses aren't always uniform.

YOFOO includes handling for:

- Different date representations.
- Fields returned as lists or individual values.
- Missing registration information.
- Alternative email fields.
- Fallback extraction from raw WHOIS text.
- WHOIS connection timeouts and lookup errors.

---

◈ PROJECT STRUCTURE

YOFOO/
│
├── yofoo.py
├── README.md
│
└── assets/
    ├── yofoo-logo.svg
    ├── terminal-preview.svg
    └── yofoo-flow.svg

The SVG files are documentation and branding assets. They aren't required to execute the Python program.

---

◈ ROADMAP

Where YOFOO is heading.

Planned improvement| Status
Core WHOIS lookup| Implemented
CLI argument support| Implemented
Date normalization| Implemented
Email extraction fallback| Implemented
Timeout control| Implemented
Error handling| Implemented
IP address information| Planned
RDAP integration| Planned
Improved response parsing| Planned
Additional CLI options| Planned
More output customization| Planned

The roadmap represents intended development, not guaranteed release dates.

---

◈ IMPORTANT INFORMATION

- WHOIS responses vary between registries and registrars.
- Some domain registration information may be incomplete, restricted or redacted.
- Contact details are not guaranteed to be publicly available.
- A failed WHOIS connection does not necessarily mean a domain does not exist.
- YOFOO displays information returned by external WHOIS services and does not independently verify its accuracy.

---

◈ ABOUT THE CREATOR

<p align="center">
  <img src="assets/yofoo-logo.svg" width="65" alt="YOFOO">
</p><h3 align="center">Muhammad Uzair Shah</h3><p align="center">
  Creator and developer of YOFOO.
</p><p align="center">
  <a href="https://github.com/uzairtechguide">
    <img src="https://img.shields.io/badge/GITHUB-UzairTechGuide-181717?style=for-the-badge&logo=github" alt="GitHub">
  </a>
  <a href="https://youtube.com/@muhammduzairshah23">
    <img src="https://img.shields.io/badge/YOUTUBE-UzairTechGuide-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube">
  </a>
</p><p align="center">
  <a href="https://github.com/uzairtechguide/YOFOO">
    <strong>Explore the repository →</strong>
  </a>
</p>---

<p align="center">
  <img src="assets/yofoo-logo.svg" width="42" alt="YOFOO">
</p><h2 align="center">YOFOO</h2><p align="center">
  <strong>Keep it minimal. Keep it informative.</strong>
</p><p align="center">
  <sub>Built with Python and curiosity.</sub>
</p>
