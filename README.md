# Silver Cover

Welcome to **Silver Cover**! This guide walks you through everything you need to know about the program, from what it does to how to install and run it on both Windows and Linux systems. No prior expertise is required—just follow along step by step.

---

## Table of Contents

1. [What Is SilverCover?](#what-is-silvercover)
2. [How It Works (The Core Workflow)](#how-it-works-the-core-workflow)
3. [Installation Guide — Windows & Linux](#installation-guide--windows--linux)
4. [Understanding the Components](#understanding-the-components)
5. [How to Run SilverCover](#how-to-run-silvercover)

---

## What Is SilverCover?

**SilverCover.py** is a command-line tool that combines three powerful techniques:

- **Encryption** (using AES-GCM, a strong modern encryption standard)
- **RSA encryption** (for securing the authentication tag)
- **Steganography** (hiding data inside an innocent-looking "cover" file)

### The Big Idea

Imagine you have a secret document. Instead of storing it in plain sight where anyone could find it, SilverCover hides your encrypted data *inside* another harmless file—like hiding a message inside a large photo or video. To the average observer, the cover file looks completely normal and contains nothing suspicious. Your real data is safely hidden within it.

The name **"Silver Cover"** reflects this concept: a **cover file** that "covers" (hides) your real data from view.

### What Can It Do?

| Feature | Description |
|---------|-------------|
| 🔐 Encrypt files | Hide an encrypted file inside a cover file |
| 🔓 Decrypt files | Extract and decrypt the hidden data back to its original form |
| 🎨 Steganography | Inject one file into another, or extract it back out |
| ✍️ Text encryption | Encrypt plain text messages directly |
| 🔑 Key generation | Create random AES keys for you automatically |

---

## How It Works (The Core Workflow)

When you encrypt a file, SilverCover runs through this pipeline:

```
Your Secret Data
        │
        ▼
   ┌─────────────┐
   │  Step 1:    │  Encrypt your data with AES-GCM
   │  AES Encrypt│  (Major Key = cipher key, Minor Key = nonce)
   └─────────────┘
        │
        ▼
   ┌─────────────┐
   │  Step 2:    │  Encrypt just the small "tag" with RSA
   │  RSA Encrypt│  (makes it easier to hide)
   └─────────────┘
        │
        ▼
   ┌─────────────┐
   │  Step 3:    │  Hide everything inside a cover file
   │  Stego      │  using a hidden delimiter
   └─────────────┘
        │
        ▼
   Output: "coverfile.s" (your stego-covered file)
```

**To decrypt**, the process simply runs in reverse—extract, RSA-decrypt the tag, then AES-decrypt to recover your original data.

&gt; ⚠️ **Important Security Note:** The program includes some *hardcoded default keys*. This makes it great for hiding/obfuscating data and learning how steganography works—but if you're protecting truly sensitive information from determined attackers, you should always generate your own custom keys (using the `-gmnk` and `-gmjk` commands).

---

## Installation Guide — Windows & Linux

Follow these steps carefully. We'll install Python first, then set up a virtual environment to keep things clean, and finally install all required libraries.

### Step 1: Install Python First

#### On Windows
1. Go to the official website: **https://www.python.org/downloads/**
2. Click **"Download Python"** (e.g., Python 3.x)
3. Run the installer
4. ⚠️ **Very Important:** During installation, check the box that says **"Add Python to PATH"** before clicking Install. This ensures you can run Python from anywhere in your terminal/command prompt.

#### On Linux (Ubuntu/Debian)
Open your terminal and run:
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

&gt; 💡 **Quick Test:** After installing, open a new terminal and type `python --version` or `python3 --version`. If it shows a version number like `Python 3.11.x`, Python is installed correctly!

---

### Step 2: Create a Virtual Environment (venv)

A virtual environment keeps your project's libraries separate from everything else on your computer—this prevents conflicts and makes cleanup easy.

#### On Windows
Open **Command Prompt** or **PowerShell**, then run:
```cmd
cd path\to\your\silvercover\folder
python -m venv myenv
```

#### On Linux
Open your terminal, then run:
```bash
cd /path/to/your/silvercover/folder
python3 -m venv myenv
```

&gt; 💡 This creates a folder called `myenv` (you can name it anything) inside your project directory. It contains all the Python tools needed to run this program safely.

---

### Step 3: Activate the Virtual Environment

You must activate the environment before installing libraries or running the program.

#### On Windows
```cmd
# If you created myenv with Command Prompt:
myenv\Scripts\activate

# If you're using PowerShell instead:
.\myenv\Scripts\Activate.ps1
```

#### On Linux
```bash
source myenv/bin/activate
```

&gt; 💡 Once activated, you'll see something like `(myenv)` at the start of your command line. This confirms you're working inside the virtual environment. **Deactivate it** later with `deactivate` when you're done.

---

### Step 4: Install Required Libraries Using req.txt

The program comes with a file called **`req.txt`** that lists every library it needs. We'll use `pip` to install them all at once—this is the easiest and safest method.

#### On Windows
```cmd
pip install -r req.txt
```

#### On Linux
```bash
pip3 install -r req.txt
```

&gt; 💡 This single command reads the `req.txt` file and installs **all** required libraries automatically (including AES, RSA crypto tools, colored terminal output, and argument parsing). Wait for it to finish—this may take a minute or two.

---

### ✅ Installation Complete!

You're all set. You now have Python installed, a clean virtual environment ready, and every library the program needs. Let's move on to understanding how everything works inside.

---

## Understanding the Components

SilverCover is built from **5 main components (classes)**. Think of each class as a specialized "worker" with its own job. Together, they form a well-organized team that handles your data safely.

### 📁 The Big Picture: How Classes Work Together

```
PlayGround  ← reads your commands and decides what to do
    │
    ├──► Loader      ← handles reading/writing files
    ├──► KeyGenerator← creates & checks your encryption keys
    ├──► Injector    ← hides/extracts data inside cover files
    └──► Encryptor   ← does the actual AES + RSA encryption
```

---

### 1. 📂 `Loader` — The File Handler

**What it's for:** This is the simplest component. It wraps up all the boring file operations (opening, reading, writing) so the rest of the program doesn't have to deal with messy code. You can think of it as a "file assistant."

| Function | What It Does |
|----------|--------------|
| `__init__()` | Sets up the class (initializes an unused placeholder). |
| `Load(FileName)` | Opens a file and reads its contents, returning them as raw data. Exits gracefully if something goes wrong. |
| `SaveFile(FileName, FileData)` | Writes your data back to a file. Shows success or error messages. |

&gt; 💡 **Why it matters:** Without this helper, the program would be cluttered with repetitive code just for opening files. It keeps things clean and reliable.

---

### 2. 🔑 `KeyGenerator` — The Key Manager

**What it's for:** Encryption is only as strong as your keys. This component generates random AES keys (both "minor" and "major") and validates them to make sure they're the correct length before use. It also holds a set of **default keys** you can use if you want quick testing.

| Function | What It Does |
|----------|--------------|
| `__init__()` | Defines an alphabet of characters (letters, numbers, symbols) used to build random keys, plus 26 default minor and major keys for fallback use. |
| `GenerateRandomMinorKey()` | Creates a **12-character** key at random and checks it's valid. |
| `GenerateRandomMajorKey()` | Creates a **32-character** key at random and checks it's valid. |
| `ValidateMinorKey(MinorKey)` | Confirms the minor key is exactly 12 characters long. |
| `ValidateMajorKey(MajorKey)` | Confirms the major key is exactly 32 characters long. |
| `GenerateRandomMinorKeyList(Count)` | Generates a list of N random minor keys at once. |
| `GenerateRandomMajorKeyList(Count)` | Generates a list of N random major keys at once. |

&gt; 💡 **Quick tip:** The "minor key" is short (12 chars) and acts as the *nonce* (a unique value for each encryption). The "major key" is longer (32 chars) and is the main cipher key. You can generate your own with `-gmnk` and `-gmjk`.

---

### 3. 🎨 `Injector` — The Steganography Engine

**What it's for:** This is where the magic of hiding happens! It injects secret data into a cover file (or extracts it back out) using a clever **delimiter-based scheme**. A hidden delimiter string called **"SpectreSplit"** acts as a marker that separates your real cover content from your hidden payload.

| Function | What It Does |
|----------|--------------|
| `__init__()` | Sets up the file handler and builds the hidden "SpectreSplit" delimiter (encoded with base64 so it's invisible). |
| `Steg(Data1, Data2)` | Hides data by combining: **Cover + Splitter + Secret**. The cover is Data1; your secret is Data2. |
| `DeSteg(Data)` | Extracts the hidden data by splitting on the delimiter marker. Returns both parts. |
| `StegFile(StegFileName, InjectFileName)` | Loads two files and injects one into the other, saving the result as a `.s` file. |
| `DeStegFile(DeStegFileName)` | Extracts hidden data from a `.s` file and saves each part separately. |

&gt; 💡 **How it works:** If your cover file is a large image or video, adding a few hundred bytes of encrypted secret won't change its appearance at all! This is the beauty of steganography—your secret rides along unnoticed.

---

### 4. 🔐 `Encryptor` — The Encryption Core (The Heart of the Program)

**What it's for:** This is the most important component. It performs the actual AES-GCM and RSA encryption, plus orchestrates the full file-encryption pipeline. It supports both your custom keys and default keys.

| Function | What It Does |
|----------|--------------|
| `__init__()` | Sets up all helper classes (Loader, Injector, KeyGenerator) and loads the default key lists. |
| `ValidateMajorKey(MajorKey)` / `ValidateMinorKey(MinorKey)` | Double-checks your keys are the correct length before encrypting. |
| `AESEncrypt(Data, MajorKey, MinorKey)` | Encrypts data with AES-GCM using your keys. Returns cipher text + tag. |
| `AESDecrypt(Data, Tag, MajorKey, MinorKey)` | Decrypts and verifies the tag. Fails safely if the key is wrong (protects you from mistakes). |
| `DefAESEncrypt(Data)` | Encrypts using a randomly chosen default key pair (great for quick tests). |
| `DefAESDecrypt(Data, Tag)` | Tries all 26×26 default key combinations until one works (a built-in brute-force fallback). |
| `RSAEncrypt(Data)` | Encrypts the small AES tag using a hardcoded public RSA key. |
| `RSADecrypt(Data)` | Decrypts using the matching hardcoded private RSA key. |
| `EncryptFile(FileName)` | **Full pipeline:** Load → AES encrypt → RSA-encrypt tag → hide in cover file → save as `.e`. |
| `DecryptFile(FileName)` | **Reverse pipeline:** Extract → RSA-decrypt tag → AES-decrypt → recover original. |
| `EncryptText(Text)` | Encrypts a plain-text message (saved as `Txt.e`). Shows the cipher and decryption key. |
| `DecryptText(EncryptedTxtFileName)` | Decrypts encrypted text back into readable plaintext. |

&gt; 💡 **Why two keys?** AES-GCM needs both a *key* (major) and a *nonce* (minor). Using RSA to encrypt just the small authentication tag keeps your hidden payload compact—less data means easier hiding!

---

### 5. 🎮 `PlayGround` — The Command Center

**What it's for:** This is the "front-end" or user interface of the program. It reads what you type in the command line and decides which operation to run, then hands off to the correct class. Think of it as a smart dispatcher that routes your requests to the right worker.

| Function | What It Does |
|----------|--------------|
| `__init__()` | Sets up the placeholder (initializes an unused variable). |
| `Home()` | Checks each command you provide and performs the matching action—encrypt, decrypt, generate keys, encrypt text, etc. Warns you if a required argument is missing. |

&gt; 💡 **Why it matters:** This makes the program easy to use. You don't need to remember complex code—you just type simple commands like `-e` (encrypt) or `-d` (decrypt), and `PlayGround` handles everything else.

---

## How to Run SilverCover

Now that you've installed everything, let's put it all together! Open your terminal/command prompt, navigate to your project folder, **activate your virtual environment**, then run the program with Python.

### 🚀 Basic Commands

#### 🔐 Encrypt a File
```bash
python SilverCover.py -e secret.txt -o cover.s -mnk "12charkey" -mjk "32charkey"
```
This encrypts `secret.txt` and hides it inside a new file called `cover.s`.

#### 🔓 Decrypt a File
```bash
python SilverCover.py -d cover.s -mnk "12charkey" -mjk "32charkey"
```
This extracts and decrypts the hidden data back to its original form.

&gt; 💡 **Note:** You can use `'def'` instead of typing your own keys to use a random default key pair (great for testing, but not recommended for real secrets).

---

#### 🔑 Generate Your Own Keys
```bash
python SilverCover.py -gmnk y   # generates a random minor key
python SilverCover.py -gmjk y   # generates a random major key
```

&gt; 💡 **Pro tip:** Save the generated keys somewhere safe—you'll need them to decrypt your files later!

---

#### 🎨 Steganography (Hide One File Inside Another)
```bash
python SilverCover.py -s cover.bin -f secret.txt
```
This injects `secret.txt` into `cover.bin`, hiding it inside the larger file.

---

#### 🔓 Extract Hidden Data
```bash
python SilverCover.py -ds cover.s
```
This extracts the hidden payload from your `.s` stego file.

---

#### ✍️ Encrypt Plain Text
```bash
python SilverCover.py -et "Hello World"
```
This encrypts a text message directly and shows you the result plus the decryption key.

---

### 📋 Command Reference Cheat Sheet

| Flag | Purpose | Example |
|------|---------|---------|
| `-e` | Encrypt a file | `-e secret.txt -o cover.s` |
| `-d` | Decrypt a file | `-d cover.s` |
| `-mnk` | Minor key (12 chars) | `-mnk "mysecretkey"` |
| `-mjk` | Major key (32 chars) | `-mjk "mylongersecretkeyhere"` |
| `-s` | Stego inject a file | `-s cover.bin -f secret.txt` |
| `-ds` | De-stego extract data | `-ds cover.s` |
| `-gmnk` | Generate minor key | `-gmnk y` |
| `-gmjk` | Generate major key | `-gmjk y` |
| `-et` | Encrypt text | `-et "Hello World"` |
| `-dt` | Decrypt text | (use output filename) |
| `-o` | Output file name | `-o cover.s` |

---

## 🎉 You're All Done!

Congratulations! You now understand:
- ✅ **What** SilverCover does and **why** it's useful
- ✅ **How to install** it on both Windows and Linux (Python → venv → libraries)
- ✅ **Every component**, class, and function inside the program
- ✅ **How to run** all its features

### A Few Final Tips

1. **Always back up your keys!** If you lose them, you can't decrypt your hidden files.
2. **Use custom keys for real secrets.** The default keys are convenient but not secure against determined attackers.
3. **Keep the original cover file safe.** Your secret lives inside it—lose the cover, and you lose your data.

Happy encrypting! 🔐✨

---
