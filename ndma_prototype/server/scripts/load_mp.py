from ndma_trainings.models import State, District

mp = State.objects.create(name="Madhya Pradesh")

districts = ["Bhopal", "Indore", "Gwalior", "Jabalpur", "Ujjain"]

for d in districts:
    District.objects.create(state=mp, name=d)

print("MP data inserted!")
