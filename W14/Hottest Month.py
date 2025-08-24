import csv
import numpy as np
def max_city_temp(csv_filename, city):
    with open(csv_filename, "r") as raw:
                
        # print(csv.reader(raw,delimiter = ','))
        # list1= []
        # list2=[]
        # for row in csv.reader(raw,delimiter = ','):
            # print(row)
            # list1.append(row)
        # for i in list1:
            # if i[0].lower() == city.lower():
                # for j in range(1,len(i)):
                    # list2.append(float(i[j]))
                # return float(max(list2))
                
        reader = csv.reader(raw)        
        data_2d = list(reader)
        data_2d.pop(0)
        data_2d.sort(key=lambda row: row[0])
        
        # Convert the 2D list to a numpy array and extract city names and temperatures
        data_array=np.array(data_2d)
        data_index=data_array[:, 0]
        data_array=np.delete(data_array, (0), axis=1).astype(np.float)
        
        for index in range(0,len(data_index)):
            value = data_index[index]
            indexid=[index]
            if city == value:
                break
        
        return float(np.max(data_array[indexid]))

# print(max_city_temp('max_temp.csv','Melbourne'))