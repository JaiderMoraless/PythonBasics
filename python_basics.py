## List of common diseases
"""

diseases = ["diabetes", "hypertension", "asthma", "anemia", "migraine"]

for disease in diseases:
  print(disease)

"""# Patient information stored as a dictionary"""

patient = {
    "name": "Maria",
    "age": 45,
    "diagnosis": "hypertension",
    "city": "Medellin"
}

print(patient["name"])
print(patient["diagnosis"])

"""## This function classifies patients by age group"""

def classify_age(age):
  if age < 40:
    return "young"
  elif age <= 60:
    return "middle-aged"
  else:
    return "senior"

print(classify_age(patient["age"]))
