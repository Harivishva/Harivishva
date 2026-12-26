<p align="center">
  <img src="assets/header.svg" width="100%" alt="Hari Vishva. I build software that keeps working when things go wrong: failure simulators, offline sensor networks, local-first Android apps, and rules that show their evidence.">
</p>

<p align="center">
  <a href="https://hari-vishva-portfolio.netlify.app/"><b>Portfolio</b></a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/hari-vishva-s/"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="https://hari-vishva-portfolio.netlify.app/#contact"><b>Contact</b></a>
</p>

## About

I'm a second-year Integrated M.Tech Software Engineering student at VIT Vellore, in Tamil Nadu, India.

One question runs through most of what I build: what happens when a part of this fails? A package breaks, the network disappears, a camera sees nothing useful, an AI model is unavailable. Answering it has taken me from graph algorithms to LoRa radios, and most of my projects run offline or on your own device.

**I'm open to internships and collaborations** in full-stack development, applied AI, Android and IoT.

## Building now

The source of these four isn't public yet.

- **Codalume** reads an unfamiliar codebase without running it, maps its architecture, and shows what a change would affect. Each finding links to its evidence in the code.<br>
  <sub>v0.1 in development · Next.js, NestJS, PostgreSQL, Python</sub>
- **Lectern** gives students reminders, a timetable, a document scanner and a focus timer, in an Android app with no internet permission.<br>
  <sub>Version 1.0 release candidate, being tested on a real phone · Kotlin, Jetpack Compose, Room</sub>
- **Aura** is a voice-first Android assistant that plans the steps, asks before anything consequential, and says when it couldn't verify a result.<br>
  <sub>Early build, not yet tested on a device · Kotlin, Jetpack Compose, ML Kit</sub>
- **NexGrade planner** builds clash-free VIT course timetables around your slot and faculty preferences.<br>
  <sub>Working locally, not deployed · JavaScript, Supabase with row-level security</sub>

## Featured projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Harivishva/DependenSee"><img src="assets/card-dependensee.svg" width="100%" alt="A failed package called bytes affects body-parser, then express, then the app"></a>
      <h3><a href="https://github.com/Harivishva/DependenSee">DependenSee</a></h3>
      <p>Fail any package in your dependency graph and watch the damage spread, hop by hop. The graph algorithms are written from scratch, and vulnerability data comes from OSV.dev.</p>
      <p><code>React</code> <code>TypeScript</code> <code>FastAPI</code> <code>SQLite</code> <code>Cytoscape.js</code></p>
      <p><b>Live:</b> <a href="https://dependensee.onrender.com/">open the demo</a> (takes up to a minute to wake)</p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Harivishva/VisionPath-AI"><img src="assets/card-visionpath.svg" width="100%" alt="Camera and microphone input reach a safety rule that quotes its evidence and waits for staff review"></a>
      <h3><a href="https://github.com/Harivishva/VisionPath-AI">VisionPath-AI</a></h3>
      <p>Turns a webcam and microphone into a structured intake summary for emergency staff. Alerts come from plain rules that quote the patient's words, so no AI model can block or change one.</p>
      <p><code>Python</code> <code>FastAPI</code> <code>Next.js</code> <code>MediaPipe</code> <code>Whisper</code></p>
      <p><b>Prototype:</b> decision support, not a diagnostic device</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Harivishva/ResiliMesh"><img src="assets/card-resilimesh.svg" width="100%" alt="Node A at the river sends over LoRa to node B on the hillside, which relays to node C at the rescue team"></a>
      <h3><a href="https://github.com/Harivishva/ResiliMesh">ResiliMesh</a></h3>
      <p>Flood and landslide sensors for places with no signal. Readings hop over LoRa from the river to a hillside relay to the rescue team, whose dashboard runs on the ESP32 itself.</p>
      <p><code>C++</code> <code>ESP32</code> <code>LoRa</code> <code>Arduino</code></p>
      <p><b>Hackathon prototype:</b> three nodes, built at INNOHACK 2.0</p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Harivishva/Silent-SOS-Device"><img src="assets/card-silent-sos.svg" width="100%" alt="Short noise spikes are ignored; three real taps arm the alert"></a>
      <h3><a href="https://github.com/Harivishva/Silent-SOS-Device">Silent SOS Device</a></h3>
      <p>Three taps on a hidden sensor send your GPS location to a paired phone over Bluetooth. The firmware tells a tap from electrical noise by how long the signal lasts.</p>
      <p><code>C++</code> <code>ESP32</code> <code>GPS</code> <code>Bluetooth</code></p>
      <p><b>Working prototype:</b> built for a competition</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Harivishva/NexGrade"><img src="assets/card-nexgrade.svg" width="100%" alt="Grades S and A with four credits each give a GPA of 9.50"></a>
      <h3><a href="https://github.com/Harivishva/NexGrade">NexGrade</a></h3>
      <p>GPA, CGPA and target calculators for VIT students. It installs like an app, works offline, needs no account and never uploads your grades.</p>
      <p><code>JavaScript</code> <code>HTML</code> <code>CSS</code> <code>Service worker</code></p>
      <p><b>Live:</b> <a href="https://nexgrade.netlify.app/">nexgrade.netlify.app</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Harivishva/BiLi-Fair"><img src="assets/card-bili-fair.svg" width="100%" alt="Section of the hood with four LED wavelengths and a spectral sensor"></a>
      <h3><a href="https://github.com/Harivishva/BiLi-Fair">BiLi-Fair</a></h3>
      <p>A hood that would screen newborns for jaundice by reading skin colour at several wavelengths, designed to account for skin tone. The repository holds the CAD model and the controller schematic.</p>
      <p><code>KiCad</code> <code>SolidWorks</code> <code>ESP32</code></p>
      <p><b>Design stage:</b> no firmware or clinical testing yet</p>
    </td>
  </tr>
</table>

## Recognition

- **5th place and ₹25,000**, The Next G.D. Naidu Challenge, for Silent SOS ([post](https://www.linkedin.com/feed/update/urn:li:activity:7483829493393149953/))
- **Offline finalist**, Dexathon at Sathyabama Institute, for VisionPath-AI in a team of four ([post](https://www.linkedin.com/feed/update/urn:li:activity:7525600547966619648/))
- **All India Rank 116**, Nexus AI Quiz Ignite 2026, with a score of 15 out of 15 ([post](https://www.linkedin.com/feed/update/urn:li:activity:7488153378246651904/))

## Tech stack

Everything here is used in a project above.

| Area | What I use |
|---|---|
| **Languages** | <img src="https://skillicons.dev/icons?i=py,ts,js,kotlin,cpp" height="32" alt=""><br>Python, TypeScript, JavaScript, Kotlin, C++ |
| **Frontend** | <img src="https://skillicons.dev/icons?i=react,nextjs,tailwind,vite,html,css" height="32" alt=""><br>React, Next.js, Tailwind CSS, Vite, HTML, CSS |
| **Backend** | <img src="https://skillicons.dev/icons?i=fastapi,nestjs,nodejs" height="32" alt=""><br>FastAPI, NestJS, Node.js, WebSockets, SQLAlchemy |
| **Android** | <img src="https://skillicons.dev/icons?i=androidstudio,gradle" height="32" alt=""><br>Jetpack Compose, Room, Hilt, WorkManager, CameraX |
| **Data** | <img src="https://skillicons.dev/icons?i=postgres,sqlite,supabase" height="32" alt=""><br>PostgreSQL, SQLite, Supabase |
| **AI and vision** | <img src="https://skillicons.dev/icons?i=opencv" height="32" alt=""><br>OpenCV, MediaPipe, Whisper, librosa, ML Kit |
| **Hardware** | <img src="https://skillicons.dev/icons?i=arduino" height="32" alt=""><br>ESP32, Arduino, LoRa, GPS, KiCad |
| **Testing and delivery** | <img src="https://skillicons.dev/icons?i=git,docker,netlify" height="32" alt=""><br>Pytest, Playwright, Vitest, Git, Docker, Render, Netlify |

## How I work

- **Plan for the failure first.** If the network, the sensor or the model is missing, the rest should still work and say what is missing.
- **Show the evidence.** A result should point to where it came from. If something wasn't measured, the software says so and doesn't guess.
- **Keep data close.** If a feature can run on the device, it does.
- **Build it to understand it.** DependenSee's heaps, hash tables and graph searches are written by hand, with no graph library underneath.

## GitHub activity

<p align="center">
  <img src="assets/stats.svg" width="49%" alt="Contributions, active days, projects with code and languages used">
  <img src="assets/languages.svg" width="49%" alt="Share of each language in my public repositories">
</p>

<p align="center">
  Have an internship, a project or a hard problem in mind? <a href="https://hari-vishva-portfolio.netlify.app/#contact">Send me a message</a>.
</p>
