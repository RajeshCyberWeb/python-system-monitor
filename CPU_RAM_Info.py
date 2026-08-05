import psutil


print(f"Here's a information  of CPU is : {psutil.cpu_percent(interval=1)}")


ram=psutil.virtual_memory()
print("Total,",ram.total)
print("Available",ram.available)
print("Percentage:",ram.percent)