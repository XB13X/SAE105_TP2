import csv
from matplotlib import pyplot as plt


temps = []
altitude = []
temp_int = []
temp_ext = []
pression = []
latitude = []
longitude = []

with open("Donnees.csv", newline='', encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)  


    for row in reader:
        if row:
            data = row[0].split(";")

            temps.append(data[0])
            latitude.append(float(data[1]))
            longitude.append(float(data[2]))
            altitude.append(float(data[3]))
            temp_int.append(float(data[5]))
            temp_ext.append(float(data[6]))
            pression.append(float(data[8]))

alt_max = max(altitude)
print("Altitude maximale :", alt_max, "m")



plt.figure()
plt.plot(temp_int, label="Température intérieure")
plt.plot(temp_ext, label="Température extérieure")
plt.xlabel("Temps (échantillons)")
plt.ylabel("Température (°C)")
plt.legend()
plt.title("Température en fonction du temps")
plt.show()




plt.figure()
plt.plot(altitude, temp_ext)
plt.xlabel("Altitude (m)")
plt.ylabel("Température extérieure (°C)")
plt.title("Température extérieure en fonction de l'altitude")
plt.show()




plt.figure()
plt.plot(altitude, pression)
plt.xlabel("Altitude (m)")
plt.ylabel("Pression (hPa)")
plt.title("Pression en fonction de l'altitude")
plt.show()


plt.figure()
plt.plot(longitude, latitude)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Trajectoire du ballon sonde")
plt.show()
