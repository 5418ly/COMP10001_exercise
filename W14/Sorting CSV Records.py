import csv
def sort_records(arg, output):
    with open(arg, "r") as raw:
        reader = csv.reader(raw)
        data_2d = list(reader)
        heading = data_2d[0]
        data_2d.pop(0)
        data_2d.sort(key=lambda args: args[0])
        data_2d.insert(0, heading)
        # print(data_2d)
        
    with open(output, "w") as tar:
        writer = csv.writer(tar)
        writer.writerows(data_2d)
        
# sort_records('max_temp.csv', 'sorted.csv')