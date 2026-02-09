# YOLODOOM – Real-Time Enemy Detection Bot for DOOM

This project implements a real-time computer vision bot that detects enemies in **DOOM + DOOM II** using YOLO and controls the game through screen capture and input automation.

---

## 📋 Requirements

- Windows 10 / 11  
- Python 3.10+  
- DOOM + DOOM II (Windowed or Borderless mode)  
- GPU recommended  

---

## ⚙️ Setup

Open a terminal inside the project folder:

```
AimDoomBot
```

### 1. Create virtual environment

```bat
python -m venv yolodoom
```

### 2. Activate environment

**PowerShell**

```powershell
.\yolodoom\Scripts\Activate.ps1
```

**CMD**

```bat
yolodoom\Scripts\activate.bat
```

You should see:

```
(yolodoom)
```

---

### 3. Install dependencies

```bat
pip install -r requirements.txt
```

---

## ▶️ Running the Project

The project **must be executed with Administrator privileges**.

### Steps

1. Right-click on `run.bat`  
2. Click **Run as administrator**  
3. Confirm the Windows UAC popup  

The script will automatically use the `yolodoom` virtual environment and start the bot.

---

## 🎮 Important Notes

- DOOM must be running before launching the bot  
- Video mode must be:
  - Windowed  
  - Borderless Windowed  

**Exclusive fullscreen will NOT work.**

---

## 🧪 Troubleshooting

### Missing module errors

Example:

```
No module named 'cv2'
```

Solution:

```bat
pip install opencv-python
```

Always install packages **inside the yolodoom environment**.

---

### Window not found error

Ensure:

- Game is open  
- Title contains the exact name of the game's window  
- Game is not minimized  

---

## 📜 License

Educational and research purposes only.
