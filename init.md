# Custom AI Desktop Companion

A ground-up recreation of a modular desktop assistant. This project aims to build an open-source alternative to commercial AI pets for under ₹2,500 ($30).

## 🏗️ System Architecture
The project is built as a modular dashboard application that handles real-time data fetching and UI rendering.

### 1. Hardware Layer
* **Brain:** ESP32 (for low-power) or Raspberry Pi Zero (for full Python support) .
* **Visuals:** SPI-based LCD (ST7789 or GC9A01 Round Display) .
* **Inputs:** Physical tactile buttons or a rotary encoder for menu navigation .

### 2. Software Layer (Logic to Implement)
To recreate the functionality, you will need to develop the following handlers:

* **API Client:** Fetches JSON data from OpenWeatherMap (Weather), Yahoo Finance (Stocks/Gold), and Google Calendar (Agenda) .
* **Media Controller:** Connects to the Spotify Web API to sync playback status and display album art .
* **HID Emulator:** (If using ESP32) Sets the device as a USB Keyboard to send macros/shortcuts to your PC .
* **UI Engine:** Manages a dot-matrix clock display and handles screen refreshing .

## 🛠️ Implementation Plan

### Phase 1: Environment Setup
1. Initialize a project using **PlatformIO** (C++) or **MicroPython**.
2. Install display drivers (e.g., `TFT_eSPI` for ESP32 or `Luma.LCD` for Raspberry Pi) .

### Phase 2: Core Services
1. **Wi-Fi Manager:** Create a routine to connect and handle reconnection logic .
2. **Clock Sync:** Use NTP (Network Time Protocol) to keep the live clock accurate .
3. **Data Fetcher:** Create a loop that updates weather and stock data every 5–10 minutes to avoid API rate limits .

### Phase 3: Desktop Integration
1. Build a "Macro" module that sends specific key combos when a button is pressed .
2. (Optional) Implement a simple web server on the device to accept file transfers or links via QR code .

## 🎨 Design Reference
* **UI Style:** Minimalist dot-matrix grids .
* **Interactions:** "Airdrop" style file sharing via local QR generation.
* **Customization:** All logic is open and moddable by the builder.

---
