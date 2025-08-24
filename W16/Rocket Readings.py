from hidden_lib import TempSensor
from hidden_lib import sensor1
from hidden_lib import bad_sensor1

def average_temp(sensor):
    # Write your code here.
    counter = 0
    reading_total = 0
    sensor.connect()
    while True:
        try:
            sensor.check_connection(sensor)
            reading_total = reading_total + next(sensor)
            counter = counter + 1
        except ValueError as msg:
            if "Alien Detected!! Shutting down sensor." == str( msg):
                raise ValueError('Alien Detected!! Shutting down sensor.')
            else:
                pass
        except StopIteration:
            sensor.disconnect()
            return (reading_total/counter,counter)
            
        

    
print(average_temp(sensor1))