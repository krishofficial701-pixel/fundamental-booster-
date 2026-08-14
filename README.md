# fundamental-booster-
# 🧑‍💻 Interactive Personal Data Collector

A simple Python project that collects basic personal information from the user and displays the entered data along with its **data type** and **memory address**.

It also calculates an approximate birth year based on the user's current age.

## 📌 Features

* 👤 Collects user's name
* 🎂 Collects user's age
* 📏 Collects user's height in meters
* 🔢 Collects user's favourite number
* 🧩 Displays the data type of each value
* 💾 Displays the memory address using Python's `id()` function
* 📅 Calculates an approximate birth year
* 👋 Displays a goodbye message at the end

## 🛠️ Technologies Used

* **Python 3**
* `datetime` module

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repository-name.git
```

### 2. Open the project folder

```bash
cd your-repository-name
```

### 3. Run the Python program

```bash
python main.py
```

## 💻 Example

### Input

```text
Welcome to the Interactive Personal Data Collector!

Please enter your name: Krish
Please enter your age: 18
Please enter your height in meters: 1.75
Please enter your favourite number: 7
```

### Output

```text
Thanks you! Here is the information we collected!

Name:Krish,(Type:<class 'str'> Memory address:...)
Age: 18,(Type:<class 'int'> Memory address:...)
Height: 1.75,(Type:<class 'float'> Memory address:...)
Favourite Number: 7,(Type:<class 'int'> Memory address:...)

Your birth year is approximately: 2008 (based on your age of 18)

Thank you for using the Personal Data Collector. Goodbye!
```

> **Note:** Memory addresses returned by `id()` can be different every time the program runs.




## 🎯 Learning Objectives

This project is useful for beginners learning Python concepts such as:

* `input()`
* Type conversion using `int()` and `float()`
* Variables
* f-strings
* `type()`
* `id()`
* Importing modules
* Working with `datetime`
* Basic user interaction

## 📄 License

This project is created for **educational and learning purposes**.
