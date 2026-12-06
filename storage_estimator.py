# Digital File Storage and Transfer Estimator

# Get information from the user
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# Calculate total storage and transfer time
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# Display the calculated results
print("Student:", student_name)
print("Total storage (MB):", round(total_mb, 2))
print("Storage in GB (1024 MB = 1 GB):", round(total_gb, 2))
print("Ideal transfer time (seconds):", round(transfer_seconds, 2))
print("Ideal transfer time (minutes):", round(transfer_minutes, 2))