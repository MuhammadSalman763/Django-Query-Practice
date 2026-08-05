from datetime import date, timedelta

from django.db.models import Avg, Count, Max
from django.db.models.functions import TruncMonth
from django.utils import timezone

from .models import Doctor, Nurse, Patient, Hospital, MedicalRecord


# ============================================================
# 1. Retrieve all patients admitted on a specific date
# ============================================================

patients = Patient.objects.filter(
    date_admitted__date=date(2026, 7, 24)
)

print("1. Patients admitted on specific date:")
print(patients)


# ============================================================
# 2. Get names of doctors who have patients with a diagnosis
# ============================================================

doctors = Doctor.objects.filter(
    patients__medical_records__diagnoses__icontains="heart"
).values_list(
    "name",
    flat=True
).distinct()

print("2. Doctors with patients having specific diagnosis:")
print(doctors)


# ============================================================
# 3. Find all patients treated by a particular nurse
# ============================================================

patients = Patient.objects.filter(
    nurse__name__icontains="sara"
)

print("3. Patients treated by Nurse Sara:")
print(patients)


# ============================================================
# 4. Retrieve contact number of doctor for a given patient
# ============================================================

patient = Patient.objects.get(id=1)

doctor_contact = patient.doctor.values_list(
    "contact_number",
    flat=True
)

print("4. Doctor contact number:")
print(doctor_contact)


# ============================================================
# 5. Get total number of patients
# ============================================================

total_patients = Patient.objects.count()

print("5. Total patients:")
print(total_patients)


# ============================================================
# 6. Find patients not assigned to any nurse
# ============================================================

patients = Patient.objects.filter(
    nurse__isnull=True
)

print("6. Patients without nurse:")
print(patients)


# ============================================================
# 7. Nurses who have patients with specific prescription
# ============================================================

nurses = Nurse.objects.filter(
    patients__medical_records__prescription__icontains="aspirin"
).distinct()

print("7. Nurses with patients having aspirin prescription:")
print(nurses)


# ============================================================
# 8. Get average age of patients
# ============================================================

average_age = Patient.objects.aggregate(
    average_age=Avg("age")
)

print("8. Average patient age:")
print(average_age)


# ============================================================
# 9. Find most recently admitted patient
# ============================================================

latest_patient = Patient.objects.order_by(
    "-date_admitted"
).first()

print("9. Most recently admitted patient:")
print(latest_patient)


# ============================================================
# 10. Doctors with more than five patients
# ============================================================

doctors = Doctor.objects.annotate(
    patient_count=Count(
        "patients",
        distinct=True
    )
).filter(
    patient_count__gt=5
)

print("10. Doctors with more than five patients:")
print(doctors)


# ============================================================
# 11. Patients admitted for more than one week
# ============================================================

patients = Patient.objects.filter(
    date_admitted__lt=timezone.now() - timedelta(days=7)
)

print("11. Patients admitted more than one week:")
print(patients)


# ============================================================
# 12. Number of patients assigned to each nurse
# ============================================================

nurses = Nurse.objects.annotate(
    patient_count=Count("patients")
).values(
    "name",
    "patient_count"
)

print("12. Number of patients per nurse:")
print(nurses)


# ============================================================
# 13. Patients who have a specific doctor
# ============================================================

patients = Patient.objects.filter(
    doctor__name__icontains="Ahmed"
)

print("13. Patients treated by Dr. Ahmed:")
print(patients)


# ============================================================
# 14. Doctors specializing in a specific medical field
# ============================================================

doctors = Doctor.objects.filter(
    specialization__icontains="cardiology"
)

print("14. Cardiology doctors:")
print(doctors)


# ============================================================
# 15. Patients treated by doctor with specific specialization
# ============================================================

patients = Patient.objects.filter(
    doctor__specialization__icontains="cardiology"
).distinct()

print("15. Patients treated by cardiologist:")
print(patients)


# ============================================================
# 16. Nurses who have not been assigned any patients
# ============================================================

nurses = Nurse.objects.filter(
    patients__isnull=True
)

print("16. Nurses without patients:")
print(nurses)


# ============================================================
# 17. Latest medical record for a given patient
# ============================================================

patient = Patient.objects.get(id=1)

latest_record = patient.medical_records.order_by(
    "-id"
).first()

print("17. Latest medical record:")
print(latest_record)


# ============================================================
# 18. Patients with a specific diagnosis
# ============================================================

patients = Patient.objects.filter(
    medical_records__diagnoses__icontains="heart"
).distinct()

print("18. Patients with heart diagnosis:")
print(patients)


# ============================================================
# 19. Doctors who have patients in a certain age group
# ============================================================

doctors = Doctor.objects.filter(
    patients__age__gte=20,
    patients__age__lte=30
).distinct()

print("19. Doctors with patients age 20-30:")
print(doctors)


# ============================================================
# 20. Patients with a specific prescription
# ============================================================

patients = Patient.objects.filter(
    medical_records__prescription__icontains="aspirin"
).distinct()

print("20. Patients with aspirin prescription:")
print(patients)


# ============================================================
# 21. Nurses who have patients with a specific age
# ============================================================

nurses = Nurse.objects.filter(
    patients__age=25
).distinct()

print("21. Nurses with patients age 25:")
print(nurses)


# ============================================================
# 22. Total number of medical records
# ============================================================

total_records = MedicalRecord.objects.count()

print("22. Total medical records:")
print(total_records)


# ============================================================
# 23. Patients treated by nurse with specific contact number
# ============================================================

patients = Patient.objects.filter(
    nurse__contact_number="03001234567"
)

print("23. Patients treated by nurse with contact number:")
print(patients)


# ============================================================
# 24. Patients treated by more than one doctor
# ============================================================

patients = Patient.objects.annotate(
    doctor_count=Count(
        "doctor",
        distinct=True
    )
).filter(
    doctor_count__gt=1
)

print("24. Patients treated by more than one doctor:")
print(patients)


# ============================================================
# 25. Doctors who treated patients with specific prescription
# ============================================================

doctors = Doctor.objects.filter(
    patients__medical_records__prescription__icontains="aspirin"
).distinct()

print("25. Doctors with patients having aspirin prescription:")
print(doctors)


# ============================================================
# 26. Patients who have not been assigned to any doctor
# ============================================================

patients = Patient.objects.filter(
    doctor__isnull=True
)

print("26. Patients without doctor:")
print(patients)


# ============================================================
# 27. Doctors who have patients admitted on a specific date
# ============================================================

doctors = Doctor.objects.filter(
    patients__date_admitted__date=date(2026, 7, 24)
).distinct()

print("27. Doctors with patients admitted on date:")
print(doctors)


# ============================================================
# 28. Number of patients admitted each month
# ============================================================

monthly_patients = Patient.objects.annotate(
    month=TruncMonth("date_admitted")
).values(
    "month"
).annotate(
    patient_count=Count("id")
).order_by(
    "month"
)

print("28. Patients admitted each month:")
print(monthly_patients)


# ============================================================
# 29. Patients with the highest age
# ============================================================

max_age = Patient.objects.aggregate(
    max_age=Max("age")
)["max_age"]

patients = Patient.objects.filter(
    age=max_age
)

print("29. Patients with highest age:")
print(patients)


# ============================================================
# 30. Nurses who have patients admitted on a specific date
# ============================================================

nurses = Nurse.objects.filter(
    patients__date_admitted__date=date(2026, 7, 24)
).distinct()

print("30. Nurses with patients admitted on date:")
print(nurses)


# ============================================================
# 31. Doctors who have patients with a specific age
# ============================================================

doctors = Doctor.objects.filter(
    patients__age=25
).distinct()

print("31. Doctors with patients age 25:")
print(doctors)


# ============================================================
# 32. Number of patients treated by each doctor
# ============================================================

doctors = Doctor.objects.annotate(
    patient_count=Count(
        "patients",
        distinct=True
    )
).values(
    "name",
    "patient_count"
)

print("32. Number of patients per doctor:")
print(doctors)


# ============================================================
# 33. Patients with a specific age
# ============================================================

patients = Patient.objects.filter(
    age=25
)

print("33. Patients age 25:")
print(patients)


# ============================================================
# 34. Nurses who have patients with a specific diagnosis
# ============================================================

nurses = Nurse.objects.filter(
    patients__medical_records__diagnoses__icontains="heart"
).distinct()

print("34. Nurses with patients having heart diagnosis:")
print(nurses)


# ============================================================
# 35. Patients treated by nurse with specific contact number
# ============================================================

patients = Patient.objects.filter(
    nurse__contact_number="03001234567"
)

print("35. Patients treated by nurse with contact number:")
print(patients)


# ============================================================
# 36. Doctors who have not been assigned any patients
# ============================================================

doctors = Doctor.objects.filter(
    patients__isnull=True
)

print("36. Doctors without patients:")
print(doctors)


# ============================================================
# 37. Patients with medical records having specific prescription
# ============================================================

patients = Patient.objects.filter(
    medical_records__prescription__icontains="aspirin"
).distinct()

print("37. Patients with medical record prescription:")
print(patients)


# ============================================================
# 38. Average age of patients treated by each doctor
# ============================================================

doctors = Doctor.objects.annotate(
    average_age=Avg("patients__age")
).values(
    "name",
    "average_age"
)

print("38. Average patient age per doctor:")
print(doctors)


# ============================================================
# 39. Doctors who have patients with specific prescription
# ============================================================

doctors = Doctor.objects.filter(
    patients__medical_records__prescription__icontains="aspirin"
).distinct()

print("39. Doctors with patients having prescription:")
print(doctors)


# ============================================================
# 40. Patients treated by doctor with specific contact number
# ============================================================

patients = Patient.objects.filter(
    doctor__contact_number="03001234567"
).distinct()

print("40. Patients treated by doctor with contact number:")
print(patients)


# ============================================================
# 41. Nurses who have patients with specific prescription
# ============================================================

nurses = Nurse.objects.filter(
    patients__medical_records__prescription__icontains="aspirin"
).distinct()

print("41. Nurses with patients having prescription:")
print(nurses)


# ============================================================
# 42. Total patients treated by nurses in specific specialization
# ============================================================

# NOTE:
# This requires Nurse model to have:
#
# specialization = models.CharField(max_length=100)
#
# Example:
#
# nurses = Nurse.objects.filter(
#     specialization__icontains="ICU"
# ).annotate(
#     patient_count=Count("patients")
# )
#
# print(nurses)


# ============================================================
# 43. Patients not assigned to any nurse
# ============================================================

patients = Patient.objects.filter(
    nurse__isnull=True
)

print("43. Patients without nurse:")
print(patients)


# ============================================================
# 44. Doctors who have patients admitted for more than one week
# ============================================================

doctors = Doctor.objects.filter(
    patients__date_admitted__lt=timezone.now() - timedelta(days=7)
).distinct()

print("44. Doctors with patients admitted more than one week:")
print(doctors)


# ============================================================
# 45. Patients with specific diagnosis treated by specific doctor
# ============================================================

patients = Patient.objects.filter(
    medical_records__diagnoses__icontains="heart",
    doctor__name__icontains="Ahmed"
).distinct()

print("45. Patients with heart diagnosis treated by Dr. Ahmed:")
print(patients)


# ============================================================
# 46. Nurses who have patients in a specific age group
# ============================================================

nurses = Nurse.objects.filter(
    patients__age__gte=20,
    patients__age__lte=30
).distinct()

print("46. Nurses with patients age 20-30:")
print(nurses)


# ============================================================
# 47. Doctors with patients with specific diagnosis and age group
# ============================================================

doctors = Doctor.objects.filter(
    patients__medical_records__diagnoses__icontains="heart",
    patients__age__gte=20,
    patients__age__lte=30
).distinct()

print("47. Doctors with patients having diagnosis and age group:")
print(doctors)


# ============================================================
# 48. Number of patients treated by each nurse in specialization


doctors = Doctor.objects.filter(
    patients__medical_records__diagnoses__icontains="heart",
    patients__age__gte=20,
    patients__age__lte=30
).distinct()

print("50. Doctors with diagnosis and age group:")
print(doctors)