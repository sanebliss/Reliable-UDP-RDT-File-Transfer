# Reliable Data Transfer (RDT 3.0) over UDP

## 📌 Overview

This project implements a **Reliable Data Transfer protocol (RDT 3.0)** over UDP using Python socket programming.

Since UDP is unreliable, this project ensures reliable communication using:

* Stop-and-Wait protocol
* Acknowledgements (ACKs)
* Retransmissions
* Packet loss simulation

---

## 🚀 Features

* Reliable file transfer over UDP
* Packet loss simulation
* Timeout handling and retransmission
* Client-server communication
* Logging for packet tracking

---

## 🛠️ Tech Stack

* Python
* Socket Programming
* UDP Protocol
* Wireshark (optional analysis)

---

## 📂 Project Structure

```bash
src/
  client_basic.py
  server_basic.py
  client_reliable.py
  server_reliable.py

docs/
  output.png
```

---

## ▶️ How to Run

### Start Server

```bash
python src/server_reliable.py
```

### Run Client

```bash
python src/client_reliable.py
```

---

## 📸 Output

See `docs/output.png`

---

## 🧠 Key Concepts

* Reliable Data Transfer (RDT 3.0)
* Stop-and-Wait Protocol
* UDP vs TCP
* Packet Loss Handling

---

## 💡 Future Improvements

* Sliding Window Protocol
* GUI-based visualization
* Performance analysis

---

## 👨‍💻 Author

Prasann Kumar
