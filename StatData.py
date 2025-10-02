# --coding:utf-8--

import os
import random
import statistics

os.system("cls")
data = []
for i in range(0,10):
    rnd = random.randint(0,40)
    data.append(rnd)
print("Raw Data: ", data)
data = sorted(data)
print("Sorted Data: ", data)
min = min(data)
max = max(data)
amp = max - min
mean = statistics.mean(data)
mode = statistics.mode(data)
median = statistics.median(data)
print("Minimum of the row:", min)
print("Maximum of the row:", max)
print("Amplitude of the row:", amp)
print("Average of the row:", mean)
print("Mode of ths row:", mode)
print("Median of the row:",median)