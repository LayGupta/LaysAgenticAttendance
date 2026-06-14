# 🎓 College Assistant Agent

An intelligent, interactive, and tool-augmented AI agent built using **LangChain** and **ChatGroq** (powered by the `llama-3.1-8b-instant` model) to assist college students. The agent is capable of processing multi-part queries, dynamically executing custom tools, and consolidating results to provide clear, human-like responses.

---

## 🛠️ Features & Tools

The agent leverages a suite of specialized tools defined in [tools.py](file:///d:/LaysAgenticAttendance/tools.py) to compute parameters, retrieve database records, and calculate college expenses:

| Tool Name | Parameters | Description |
| :--- | :--- | :--- |
| **`calculate_attendance`** | `total_classes: int`, `attended_classes: int` | Calculates attendance percentage and determines exam eligibility (threshold: $\ge 75\%$). |
| **`calculate_result`** | `marks: List[float]` | Computes average marks, assigns a grade (`A`/`B`/`C`/`D`), and determines Pass/Fail status for exactly 5 subject marks. |
| **`calculate_fee_balance`** | `total_fee: float`, `amount_paid: float` | Computes the pending tuition/registration balance. |
| **`calculate_library_fine`** | `delayed_days: int` | Computes the library fine for late book returns at a rate of ₹5 per delayed day. |
| **`calculate_hostel_fee`** | `monthly_fee: float`, `months_stayed: int` | Computes cumulative hostel accommodation fees. |
| **`get_student_information`**| `student_id: str` | Queries a mock university database for student profiles (e.g., name, department, CGPA, hosteller status) matching the registration ID. |

---

## 🏗️ Project Architecture

```mermaid
graph TD
    A[Student / Test Query] --> B[main.py: run_agent]
    B --> C[ChatGroq model: llama-3.1-8b-instant]
    C -->|Decides Tool Call| D[tools.py: Tools Selection]
    D -->|Executes| E[Specific Tool Function]
    E -->|Returns Output| F[Agent Loop Ingestion]
    F -->|Re-evaluates| C
    C -->|Final Answer| G[Consolidated Output Summary]
```

- **[main.py](file:///d:/LaysAgenticAttendance/main.py)**: Initializes the ChatGroq model, binds tools, runs a modern tool execution loop simulating the verbose `AgentExecutor` behavior, and executes an automated suite of test cases.
- **[tools.py](file:///d:/LaysAgenticAttendance/tools.py)**: Holds the individual tool definitions decorated with `@tool` schema specs and the mock student database.
- **[requirements.txt](file:///d:/LaysAgenticAttendance/requirements.txt)** & **[pyproject.toml](file:///d:/LaysAgenticAttendance/pyproject.toml)**: Project configuration and dependency manifests.

---

## 🚀 Setup & Installation

### 1. Prerequisites
- **Python**: version `3.13` or higher is recommended (as configured in `pyproject.toml`).

### 2. Clone and Setup Environment
Install dependencies:
```bash
pip install -r requirements.txt
```
Or if you are using `uv`:
```bash
uv pip install -r requirements.txt
```

### 3. Configure API Key
Create a `.env` file in the root directory and add your Groq API Key:
```env
GROQ_API_KEY=gsk_your_actual_groq_api_key_here
```

---

## 🧪 Running the Agent / Test Suite

To run the automated suite of test cases, execute:

```bash
python main.py
```

### Example Agent Loop Output

When running, the agent shows a detailed step-by-step trace of its reasoning and tool invocations:

```text
==================================================
RUNNING TEST CASE 6
User Request: I attended 80 classes out of 100. My marks are 90, 85, 88, 92 and 95. My course fee is 60000 and I paid 45000. Provide: 1. Attendance Status, 2. Grade, 3. Pending Fee.
==================================================

> Entering new AgentExecutor chain...
[Agent Decision]: Model invoked tool 'calculate_attendance' with arguments: {'attended_classes': 80, 'total_classes': 100}
[Tool Output]: {'attendance_percentage': '80.00%', 'exam_eligibility_status': 'Eligible for Exam'}
[Agent Decision]: Model invoked tool 'calculate_result' with arguments: {'marks': [90, 85, 88, 92, 95]}
[Tool Output]: {'average_marks': 90.0, 'grade': 'A', 'pass_fail_status': 'Pass'}
[Agent Decision]: Model invoked tool 'calculate_fee_balance' with arguments: {'amount_paid': 45000, 'total_fee': 60000}
[Tool Output]: {'pending_fee_amount': 15000.0}
> Finished chain.

[Final Agent Answer]:
Here is your academic and financial status:
1. **Attendance Status**: You have attended 80% of classes and are **Eligible for the Exam**.
2. **Grade**: Your average mark is **90.0** (Grade: **A**), with a **Pass** status.
3. **Pending Fee**: Your pending course fee amount is **₹15,000**.
```
