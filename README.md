# AURABAND – AI-Powered Smartband for Dementia Care

AURABAND is a **wearable smartband** designed to enhance the **safety, care, and independence of dementia patients**. It integrates **AI-driven reminders, geofencing, GPS tracking, and voice interaction** to assist caregivers and ensure patient well-being.

---

## Features

* **Real-time GPS Tracking** – Monitor the patient’s live location.
* **Geofencing Alerts** – Caregivers get notified if the patient wanders outside safe zones.
* **AI Voice Interaction** – Patients can receive reminders and interact using natural speech (via OpenAI Whisper + AI).
* **Smart Reminders** – Medication, appointments, and daily activity reminders.
* **Mobile Website/App** – Caregiver dashboard for location, alerts, and communication.
* **Energy-efficient Hardware** – Built on **ESP32** for low power consumption and connectivity.

---

## Tech Stack

### Hardware

* ESP32 microcontroller
* GPS module

### Software

* **Embedded C / MicroPython** for ESP32 firmware
* **AI & NLP** – OpenAI Whisper for voice input, LLM for smart reminders
* **Geofencing & Tracking** – GPS + AI alerts

---

## How It Works

1. Patient wears **AURABAND** (ESP32 + GPS).
2. Band continuously monitors **location, activity, and voice commands**.
3. Caregivers define **safe zones** in the mobile app.
4. If patient leaves safe zone → caregiver gets instant **alert notification**.
5. AI-powered assistant provides **reminders** (medication, daily tasks) via voice.
6. All data is synced to the **mobile app** for caregivers.

---

## Mobile App Preview

* Dashboard with **live location tracking**
* Geofence setup (map-based)
* Reminder scheduling

---

## Target Users

* Dementia/Alzheimer’s patients
* Elderly individuals needing extra care
* Caregivers & family members

---

## Prototype Image
![prototype](https://github.com/user-attachments/assets/9f659e8a-61bc-432a-8132-4dc23a904375)

