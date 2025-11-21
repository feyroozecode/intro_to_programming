age = input("Quel est ton age ? ")
is_student = input("Es-tu étudiant(e) ? (oui/non) ")

if(int(age) >= 18) and (is_student.lower() == "oui"):
    print("Tu es majeur.")
else:
    print("Tu es mineur et tu ne pas un etudiant.")