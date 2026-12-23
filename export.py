import csv

def export_trajectory(trajectory):
    with open("trajectory.csv", "w", newline="") as file:
        writer = csv.writer(file) # creates an object that writes CSV data
        writer.writerow(["x", "y", "timestamp_sec"]) # writes a single row containing the column headers
        writer.writerows(trajectory) # writes every tuple in trajectory as a separate row
