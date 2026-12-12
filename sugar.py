import matplotlib.pyplot as plt

blood_sugar_men = [113, 85, 90, 189, 120, 130, 140, 150, 260]
blood_sugar_women = [100, 110, 120, 130, 140, 150, 160, 170]

type= [blood_sugar_men, blood_sugar_women]
colors = ['blue', 'orange']
label = ['Men', 'Women']
bins =[80, 100, 120, 160]
plt.xlabel('Blood Sugar Level')
plt.ylabel('Frequency')

plt.hist(type, bins=bins, width=0.95,    color=colors, label=label, orientation ="horizontal")

plt.title("blood sugar level chart")
plt.legend()
plt.show()