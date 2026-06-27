# py_is_fast 🚀

> **Pure C++ `simdjson` boosted ultra-speed JSON parser sum agent.**
> A Python library designed to ultra-speedily parse and aggregate specific numeric data from massive batch JSON structures within a Windows environment.

---

## ⚡ Key Features

* **C++ Native Acceleration**: Executes batch calculations directly within the C++ layer using a custom Windows native engine (`ttalkkak_json.dll`), bypassing heavy Python loop overhead.
* **Chunk Streaming Optimization**: Bundles JSON data using newline (`\n`) delimiters into a single byte stream, maximizing memory buffer and pipeline efficiency.
* **Safe Fallback Mechanism**: Dynamically detects the system environment and automatically falls back to the native Python `json` module if the acceleration engine is unavailable.

---

## ⚠️ Prerequisites and Limitations

To ensure the native C++ booster engine runs properly without runtime errors, your environment and data must meet the following criteria:

1. **OS Constraint (Windows Only)**: This library is strictly optimized for the Windows compilation environment.
   * *※ Running this on macOS or Linux will disable the C++ acceleration engine, and the library will safely fall back to pure Python execution.*
2. **Data Format Constraint**: The target JSON string must contain a key named exactly **`"value"`** to hold the numeric data.
   * Example: `{"status": "success", "code": 200, "value": 12345}`
3. **Precision Constraint (Integer Strongly Recommended)**:
   * **`{"value": 12345}` (Integer)**: Guarantees 100% precision matching with Python's standard library with zero deviation, maximizing speed.
   * **`{"value": 12345.6789}` (Floating-point)**: Due to hardware-level optimizations inside `simdjson`, minor floating-point accumulation errors may occur over millions of iterations. Use only for performance-driven environments.

---

## 📦 Installation

Install the package directly from this GitHub repository using the following command in your terminal or Command Prompt (CMD):

```bash
pip install https://github.com/hsketch6-sketch/py_is_fast-.git
```

---

## 🚀 Usage

### 1. Ultra-speed Batch Summation (`fast_loads_batch_sum`)
Optimized for big data simulation environments where the exact same JSON format needs to be repeatedly parsed and aggregated millions of times.

```python
import py_is_fast

# 1. Define the target JSON string (Integer value is strongly recommended)
single_json = '{"status": "success", "code": 200, "value": 12345}'

# 2. Fire up 5,000,000 rounds of ultra-speed chunk-based streaming
# (Internally split into 1,000,000-sized chunks for native C++ execution)
total_sum = py_is_fast.fast_loads_batch_sum(single_json, total_iterations=5000000)

print(f"🎯 C++ Booster Result Sum: {total_sum}")
```

### 2. Standard JSON Module Compatibility
Includes standard parsing and serialization methods to seamlessly replace the default `json` module.

```python
import py_is_fast

# JSON Parsing (loads)
data = py_is_fast.loads('{"value": 100}')

# JSON Serialization (dumps)
json_string = py_is_fast.dumps({"status": "ok"})
```

---

* This library is currently in Alpha stage. There may be many bugs and issues.
* This library was built by a 7th grader (1st year of middle school). Please be respectful and don't pick fights for no reason.
