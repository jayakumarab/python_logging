# python_logging
python_ logging concept


# Python Logging – Complete Notes

## 1. What is Logging?

Logging means recording what happens inside a Python program.

Examples:
- Application started.
- User logged in.
- Data saved successfully.
- An error occurred.

**Tamil:** நம்முடைய program-ல் என்ன நடக்கிறது என்பதை record செய்து வைப்பதுதான் Logging.

### Why do we need Logging?

- To identify errors.
- To monitor application activities.
- To understand what happened when a program fails.
- To maintain application records.

---

## 2. Import Logging Module

Python provides a built-in `logging` module.

```python
import logging
```

No installation is required.

---

## 3. Five Logging Levels

| Level | Purpose |
|---|---|
| DEBUG | Detailed information |
| INFO | Normal application information |
| WARNING | Something needs attention |
| ERROR | An operation failed |
| CRITICAL | A serious application problem |

### Example

```python
import logging

logging.basicConfig(level=logging.DEBUG)

logging.debug("Debug message")
logging.info("Application started")
logging.warning("Low storage")
logging.error("Something went wrong")
logging.critical("Critical problem")
```

**Output:**

```text
DEBUG:root:Debug message
INFO:root:Application started
WARNING:root:Low storage
ERROR:root:Something went wrong
CRITICAL:root:Critical problem
```

---

## 4. Basic Configuration – basicConfig()

`logging.basicConfig()` is used to configure logging.

```python
import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Application started")
logging.warning("Please check the input")
logging.error("Database connection failed")
```

### Explanation

**1. filename**

```python
filename="app.log"
```

- Saves log messages inside `app.log`.
- Creates the file if it does not exist.

**2. level**

```python
level=logging.INFO
```

Records INFO and higher-level messages.

| Method | Recorded? |
|---|---|
| DEBUG | No |
| INFO | Yes |
| WARNING | Yes |
| ERROR | Yes |
| CRITICAL | Yes |

**3. format**

```python
format="%(asctime)s - %(levelname)s - %(message)s"
```

| Format | Meaning |
|---|---|
| `%(asctime)s` | Date and time |
| `%(levelname)s` | Logging level |
| `%(message)s` | Actual log message |

Example output:

```text
2026-12-01 11:00:00 - INFO - Application started
2026-12-01 11:00:01 - WARNING - Please check the input
2026-12-01 11:00:02 - ERROR - Database connection failed
```

*Note: Timestamps are illustrative.*

---

## 5. Logging Methods

```python
logging.debug("Debug message")
logging.info("Application started")
logging.warning("Warning message")
logging.error("Error message")
logging.critical("Critical message")
```

| Method | Purpose |
|---|---|
| `logging.debug()` | Detailed information |
| `logging.info()` | Normal information |
| `logging.warning()` | Warning message |
| `logging.error()` | Error message |
| `logging.critical()` | Serious error |
| `logging.exception()` | Logs an exception with traceback (normally inside except) |

---

## 6. Logging with Exception Handling

```python
import logging

logging.basicConfig(level=logging.INFO)

try:
    a = 10
    b = 0

    result = a / b

except ZeroDivisionError:
    logging.error("Cannot divide by zero")
```

**Output:**

```text
ERROR:root:Cannot divide by zero
```

**Explanation:**
- `try` contains code that may cause an error.
- `except` handles the error.
- `logging.error()` records the error message.

---

## 7. Save Logs into a File

```python
import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Application started")
logging.warning("Please check the input")
logging.error("Database connection failed")
```

This creates an `app.log` file containing the log messages.

---

## 8. Logging Flow

1. Import logging module.
2. Configure logging using `basicConfig()`.
3. Set the filename.
4. Set the logging level.
5. Set the message format.
6. Record messages using logging methods.
7. Check the generated log file.

---

## 9. Important Interview Questions

**Q1. What is logging in Python?**

Logging is the process of recording application events and errors.

**Q2. Is logging a built-in module?**

Yes. Python provides logging as a built-in module.

**Q3. What are the five logging levels?**

DEBUG, INFO, WARNING, ERROR and CRITICAL.

**Q4. What is `basicConfig()`?**

It configures the basic logging settings.

**Q5. What is the purpose of `filename`?**

It specifies the file where log messages should be saved.

**Q6. What is the purpose of `level=logging.INFO`?**

It records INFO and higher-level messages.

**Q7. What is the purpose of `logging.exception()`?**

It records an exception message along with its traceback. It is generally used inside an `except` block.

---

## 10. Practical Task

Create a file named `logging_practice.py`.

```python
import logging

logging.basicConfig(
    filename="student.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Student application started")
logging.info("Student added successfully")
logging.warning("Please check student details")
logging.error("Student file not found")
```

Run:

```powershell
python logging_practice.py
```

Check the generated `student.log` file.

---

## 11. Quick Revision

| Concept | Meaning |
|---|---|
| Logging | Recording application events |
| `import logging` | Import logging module |
| `basicConfig()` | Configure logging |
| `filename` | Save logs in a file |
| `level` | Set minimum logging level |
| `format` | Customize log message format |
| `logging.info()` | Record information |
| `logging.error()` | Record errors |

**Remember:** Logging helps developers understand, monitor and debug applications.