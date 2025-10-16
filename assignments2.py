# Athlete Metrics Analyzer
def athlete_analysis():
    # --- Input Section ---
    name = input("Name: ")
    weight = float(input("Weight (kg): "))
    height = float(input("Height (m): "))
    age = int(input("Age (years): "))
    gender = input("Gender (M/F): ").strip().upper()
    sport = int(input("Sport type (1=Endurance, 2=Strength, 3=Mixed): "))
    training_hours = float(input("Training hours per week: "))
    protein_intake = float(input("Protein intake (grams/day): "))
    current_bf = float(input("Current body fat percentage: "))
    target_bf = float(input("Target body fat percentage: "))

    # --- Calculations ---
    bmi = weight / (height ** 2)

    # BMR formulas (Mifflin-St Jeor)
    if gender == 'M':
        bmr = 88.362 + (13.397 * weight) + (4.799 * height * 100) - (5.677 * age)
        is_male, is_female = 1, 0
    else:
        bmr = 447.593 + (9.247 * weight) + (3.098 * height * 100) - (4.330 * age)
        is_male, is_female = 0, 1

    multiplier = (sport == 1) * 1.8 + (sport == 2) * 1.9 + (sport == 3) * 2.0
    tdee = bmr * multiplier

    lean_body_mass = weight * (1 - current_bf / 100)
    fat_mass = weight - lean_body_mass
    recommended_protein = lean_body_mass * 2.2
    protein_adequacy_ratio = protein_intake / recommended_protein
    body_fat_to_change = (current_bf - target_bf) * weight / 100

    # --- Status Indicators ---
    bmi_appropriate = 20 <= bmi <= 27
    training_adequate = training_hours >= 5

    male_range = 6 <= current_bf <= 17
    female_range = 16 <= current_bf <= 24
    current_bf_in_range = bool((is_male * male_range) + (is_female * female_range))

    male_target_range = 6 <= target_bf <= 17
    female_target_range = 16 <= target_bf <= 24
    target_bf_realistic = bool((is_male * male_target_range) + (is_female * female_target_range))

    protein_sufficient = 0.9 <= protein_adequacy_ratio <= 1.2
    protein_low = protein_adequacy_ratio < 0.9
    protein_high = protein_adequacy_ratio > 1.2

    performance_ready = current_bf_in_range and training_adequate and protein_sufficient

    # --- Output Section ---
    print("\n--- Athlete Profile ---")
    print(f"Name: {name}")
    print(f"Gender: {gender}")
    print(f"Age: {age}")
    print(f"Sport Type: {sport} (Multiplier: {multiplier})")

    print("\n--- Physical Measurements ---")
    print(f"Weight: {weight} kg, Height: {height} m, BMI: {bmi:.2f}")
    print(f"Current BF%: {current_bf}%, Target BF%: {target_bf}%")

    print("\n--- Body Composition ---")
    print(f"Lean Body Mass: {lean_body_mass:.2f} kg")
    print(f"Fat Mass: {fat_mass:.2f} kg")
    print(f"Body Fat to Lose/Gain: {body_fat_to_change:.2f} kg")

    print("\n--- Metabolic Calculations ---")
    print(f"BMR: {bmr:.2f} kcal/day")
    print(f"Sport Multiplier: {multiplier}")
    print(f"Athlete TDEE: {tdee:.2f} kcal/day")

    print("\n--- Nutrition Analysis ---")
    print(f"Protein Intake: {protein_intake:.2f} g/day")
    print(f"Recommended Protein: {recommended_protein:.2f} g/day")
    print(f"Protein Adequacy Ratio: {protein_adequacy_ratio:.2f}")

    print("\n--- Training ---")
    print(f"Training Hours per Week: {training_hours}")

    print("\n--- Athletic Status Indicators ---")
    print(f"1. BMI appropriate: {bmi_appropriate}")
    print(f"2. Training adequate: {training_adequate}")
    print(f"3. Current BF in athlete range: {current_bf_in_range}")
    print(f"4. Target BF realistic: {target_bf_realistic}")
    print(f"5. Protein sufficient: {protein_sufficient}")
    print(f"6. Protein low: {protein_low}")
    print(f"7. Protein high: {protein_high}")
    print(f"8. Performance ready: {performance_ready}")

