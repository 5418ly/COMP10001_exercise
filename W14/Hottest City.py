import csv
import numpy as np
def hottest_city(arg):
    with open(arg, "r") as raw:
        reader = csv.reader(raw)
        data_2d = list(reader)
        data_2d.pop(0)
        data_2d.sort(key=lambda args: args[0])
        
        data_array=np.array(data_2d)
        data_index=data_array[:, 0]
        data_array=np.delete(data_array, (0), axis=1).astype(np.float)
        
        # data_array_max by row
        data_array_maxbrow = []
        for rows in range(0,len(data_index)):
            data_array_maxbrow.append(np.max(data_array[rows,:]))
            
        # print(data_array_maxbrow)
        rlist=[]
        for rows in range(0,len(data_index)):
            if data_array_maxbrow[rows] == np.max(data_array_maxbrow):
                rlist.append(data_index[rows])
        
        # print(data_index)
        # print(data_array)
        return (float(np.max(data_array)),rlist)
# print(hottest_city('max_temp_tiny.csv'))