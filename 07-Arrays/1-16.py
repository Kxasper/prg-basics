#dobrze
# Sort the data from lowest to highest value
distances_traveled = [120, 150, 180, 90, 200, 175, 160]
# Sort the data in descending order, from highest to lowest value
daily_temperatures = [16, 17, 15, 14, 18, 19, 17, 15, 16, 18]
# Sort the data in ascending order
file_names = ["report.docx", "presentation.pptx", "data.csv", "photo.jpg", "notes.txt",
   "invoice.pdf", "resume.docx", "budget.xlsx", "meeting.mp4", "schedule.pdf"]

dis_tra_sort=sorted(distances_traveled)
print(dis_tra_sort)
dai_tem_sort=sorted(daily_temperatures, reverse=True)
print(dai_tem_sort)
file_names_sorted=sorted(file_names)
print(file_names_sorted)