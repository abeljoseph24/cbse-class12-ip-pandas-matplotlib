import matplotlib.pyplot as plt
name = ['Abel','Bharat','Sankalp','Varad']
percentage = [91, 98, 91, 97]
plt.plot(name, percentage, 'k', linewidth=5,linestyle='dotted',marker='*', markersize=10, markeredgecolor='k')
plt.xlabel('Name of student')
plt.ylabel('Percentage')
plt.title('10th Percentage Data')
plt.grid(True)
plt.show()