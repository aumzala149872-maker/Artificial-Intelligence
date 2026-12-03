# Q11. Expert System for Medical Diagnosis
# Simple rule-based demonstration

fever = input("Do you have fever? (yes/no): ").lower()
cough = input("Do you have cough? (yes/no): ").lower()
cold = input("Do you have cold? (yes/no): ").lower()
headache = input("Do you have headache? (yes/no): ").lower()

if fever == "yes" and cough == "yes" and cold == "yes":
    print("Possible condition: Flu")

elif fever == "yes" and headache == "yes":
    print("Possible condition: Fever-related illness")

elif cough == "yes" and cold == "yes":
    print("Possible condition: Common cold")

elif headache == "yes":
    print("Possible condition: Headache")

else:
    print("No matching rule found.")

print("Note: This is only an educational expert-system demonstration.")
