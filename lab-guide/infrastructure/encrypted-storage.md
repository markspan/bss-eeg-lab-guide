---
layout: default
title: Encrypted storage (VeraCrypt)
parent: How a lab is wired
grand_parent: Lab guide
nav_order: 5
---

# Encrypted storage with VeraCrypt

Research data with personal data must be handled confidentially. While your study is running, keep the data you work with in an **encrypted container**, to protect it against leaks: a file that, once opened with your password, behaves like an extra drive. Without the password, its contents cannot be read, not even when the file is copied, lost or stolen.

We use **VeraCrypt**. It is installed on every university workplace PC (UWP), and is free to download for your own computer from [veracrypt.fr](https://www.veracrypt.fr/en/Downloads.html).

<div style="text-align: center;">
  <a href="https://drive.google.com/file/d/1UVnYfGBF68TXIeAWr8iaznM0i1Mi4R0P/view?usp=sharing">Video: making an encrypted container (tutorial)</a>
</div>

## Where to put the container

**On a network drive (X or Y).** Your container then falls under the university's automatic backups. A container on your laptop's internal disk or on a portable drive works, but has no backup: a failing disk takes your data with it.

Storing personal data on portable media (external drives, USB sticks) is rarely a good idea. If you must, always encrypt it.

## Make a container (once)

1. Start VeraCrypt and click **Create Volume**. The Volume Creation Wizard opens.
2. Choose **Create an encrypted file container**. This is the right choice in almost all cases.
   - For a portable drive you can encrypt the whole drive instead: *Encrypt a non-system partition/drive*.
   - **Never** choose to encrypt the system partition. If you lose the key, all data on the PC is gone for good, and the PC no longer starts. For encrypting a whole laptop, other tools such as BitLocker are better suited; ask the CIT.
3. Choose **Standard VeraCrypt volume** (not a hidden volume).
4. Choose the **location** of the container file, for example on your Y drive.
5. Keep the default **encryption algorithm**. It is more than secure enough.
6. Choose the **size**. It depends on what you will store: EEG recordings and video take far more space than text. **The size cannot be changed afterwards**, so leave room for the whole study.
7. Choose a **password** of at least 12 to 16 characters. Use one you can remember, or a password manager: **KeePass** is available on the UWP. **Without the password, nobody can get to the data, including you.**
8. Click **Format** to create the container, then close the wizard.

## Use the container (each time)

1. Start VeraCrypt.
2. Choose a free **drive letter**, for example `P`.
3. Click **Select File** and choose your container.
4. Click **Mount**, type your password and click OK.
5. Drive `P:` now appears like an ordinary disk. Everything you save there is encrypted automatically.
6. When you are done, click **Dismount**. Closing VeraCrypt leaves the drive open: it only disappears after Dismount or a restart.

## How this fits the lab workflow

Unishare and the container do different jobs:

| | Job |
|---|---|
| **Unishare** | Gets the data off the lab PC, and is your **first backup** |
| **Encrypted container** | Keeps the data you **work with** safe from leaks while the study runs: without your password, a copied, lost or stolen file reveals nothing |

1. At the end of a session, upload your data from the lab PCs to **Unishare** (see [Lab network and data](network-and-data.md)).
2. On your own computer, mount your container and **copy** the files from Unishare into it.
3. Check the copy. **Leave the files on Unishare** as your first backup.
4. Work on the data inside the container, and dismount it when you are done.
