from typing import List, Union
from langchain_core.tools import tool

@tool
def calculate_attendance(total_classes: int, attended_classes: int) -> dict:
    """Calculates the attendance percentage and exam eligibility status based on academic history records."""
    if total_classes <= 0:
        return {"error": "Total classes must be greater than zero."}
    
    percentage = (attended_classes / total_classes) * 100
    eligible = "Eligible for Exam" if percentage >= 75 else "Not Eligible for Exam"
    
    return {
        "attendance_percentage": f"{percentage:.2f}%",
        "exam_eligibility_status": eligible
    }


@tool
def calculate_result(marks: List[float]) -> dict:
    """Calculates the average marks, grade, and pass/fail status from an array containing exactly 5 subject marks."""
    if len(marks) != 5:
        return {"error": "Please provide marks for exactly 5 subjects."}
    
    average = sum(marks) / 5
    
    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"
        
    status = "Pass" if average >= 50 else "Fail"
    
    return {
        "average_marks": round(average, 2),
        "grade": grade,
        "pass_fail_status": status
    }


@tool
def calculate_fee_balance(total_fee: float, amount_paid: float) -> dict:
    """Calculates the remaining pending tuition or balance registration fee amount."""
    pending = total_fee - amount_paid
    return {"pending_fee_amount": pending}


@tool
def calculate_library_fine(delayed_days: int) -> dict:
    """Calculates the late book submission library fine based on total delayed days (₹5 per day)."""
    fine = 5 * delayed_days
    return {"fine_amount": f"₹{fine}"}


@tool
def calculate_hostel_fee(monthly_fee: float, months_stayed: int) -> dict:
    """Calculates the cumulative compound hostel fee based on monthly operational rate and stay duration."""
    total_fee = monthly_fee * months_stayed
    return {"total_hostel_fee": total_fee}


# --- BONUS CHALLENGE TOOL ---
# --- BONUS CHALLENGE TOOL ---
@tool
def get_student_information(student_id: str) -> str:
    """Retrieves mock university profile database records matching a unique student registration ID code."""
    student_db = {
        "23BCE1468": {
            "name": "Lay Gupta",
            "department": "Computer Science & Engineering",
            "cgpa": 8.51,
            "hosteller": True
        },
        "23BCE1111": {
            "name": "John Doe",
            "department": "Information Technology",
            "cgpa": 7.80,
            "hosteller": False
        }
    }
    
    student_id_upper = student_id.upper()
    if student_id_upper in student_db:
        info = student_db[student_id_upper]
        return f"Student Found! Name: {info['name']}, Department: {info['department']}, CGPA: {info['cgpa']}, Hosteller: {info['hosteller']}"
    else:
        return f"Student ID {student_id} not found in database records."

# Bundled array registration schema mapping
all_tools = [
    calculate_attendance,
    calculate_result,
    calculate_fee_balance,
    calculate_library_fine,
    calculate_hostel_fee,
    get_student_information
]