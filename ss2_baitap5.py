# =========================================
# SMART TRIAGE KIOSK SYSTEM
# Hospital: Golden Health Hospital
# =========================================

print("===== SMART TRIAGE KIOSK SYSTEM =====")


# =========================================
# INPUT SECTION
# =========================================

patient_name = input(
    "Enter patient's full name "
    "(Example: Nguyen Van A): "
)

patient_age = int(input(
    "Enter patient's age in years "
    "(Example: 25): "
))

spo2_level = int(input(
    "Enter SpO2 level in percent "
    "(Example: 98): "
))

heart_rate = int(input(
    "Enter heart rate in bpm "
    "(Example: 75): "
))

has_insurance = input(
    "Do you have health insurance? "
    "Type only 'yes' or 'no': "
).lower()


# =========================================
# TRIAGE CLASSIFICATION
# =========================================

if spo2_level < 90 or heart_rate > 120:
    triage_result = (
        "🔴 RED ALERT - Emergency condition. "
        "Immediate treatment required."
    )

elif (
    90 <= spo2_level <= 95
    or 100 <= heart_rate <= 120
):
    triage_result = (
        "🟡 YELLOW ALERT - "
        "Need close monitoring."
    )

else:
    triage_result = (
        "🟢 GREEN - Stable condition. "
        "Regular checkup."
    )


# =========================================
# HOSPITAL FEE CALCULATION
# =========================================

base_fee = 500000

# Free for children and elderly
if patient_age < 6 or patient_age >= 80:
    hospital_fee = 0
    fee_note = "Free medical examination policy."

# 50% discount for insured patients
elif has_insurance == "yes":
    hospital_fee = base_fee * 0.5
    fee_note = "50% discount with health insurance."

# Full payment
else:
    hospital_fee = base_fee
    fee_note = "Standard medical examination fee."


# =========================================
# DIGITAL MEDICAL TICKET
# =========================================

print("\n")
print("===== DIGITAL MEDICAL TICKET =====")

print(f"Patient Name : {patient_name}")
print(f"Patient Age  : {patient_age}")
print(f"SpO2 Level   : {spo2_level}%")
print(f"Heart Rate   : {heart_rate} bpm")

print("\n--- TRIAGE RESULT ---")
print(triage_result)

print("\n--- PAYMENT INFORMATION ---")
print(f"Hospital Fee : {hospital_fee:,.0f} VND")
print(f"Note         : {fee_note}")

print("==================================")


# =========================================
# SYSTEM LOG SECTION
# =========================================

print("\n")
print("===== SYSTEM LOG =====")

print(f"patient_name  = {patient_name}")
print(f"Type -> {type(patient_name)}")

print(f"\npatient_age   = {patient_age}")
print(f"Type -> {type(patient_age)}")

print(f"\nspo2_level    = {spo2_level}")
print(f"Type -> {type(spo2_level)}")

print(f"\nheart_rate    = {heart_rate}")
print(f"Type -> {type(heart_rate)}")

print(f"\nhas_insurance = {has_insurance}")
print(f"Type -> {type(has_insurance)}")

print("==================================")