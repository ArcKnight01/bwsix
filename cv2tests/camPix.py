import cv2
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
import sys

def sensor_position(pix_x, pix_y, res_x, res_y):
    """
    a function that converts from pixel position to measurement units (meters)
    on the camera imaging sensor.
    """
    shifted_origin = True #for debugging
    sensor_width,sensor_height = (0.00368, 0.00276) #mm to meters
    origin = (res_x/2,res_y/2)
    ratio_x, ratio_y = (sensor_width/res_x, sensor_height/res_y)
    
    if shifted_origin == True:
        pix_x, pix_y = (pix_x - origin[0], pix_y - origin[1])

    sensor_pos_x, sensor_pos_y = (ratio_x*pix_x, ratio_y*pix_y)
    
    return (sensor_pos_x, sensor_pos_y)

focal_length = 0.00304 #mm is the focal length
def sensor_angle(sensor_pos_x, sensor_pos_y, f):
    """
    a function that gets the sensor angles
    """
    return((np.degrees(np.arctan2(sensor_pos_x,f)), np.degrees(np.arctan2(sensor_pos_y,f))))

    

file_name = "cactus.jpg"
img = cv2.imread(file_name)
print("resolution:", (img.shape[1], img.shape[0]), "pixels")        
img = np.flip(img, axis = 2)
plt.imshow(img)
plotted_points = [(1750, 950, "blue"), (2870, 1050, "red"), (img.shape[1]/2, img.shape[0]/2, "green")]

for point in plotted_points:
    #(1750, 950) and (2870, 1050).
    plt.plot(point[0], point[1], 'bo', color = point[2])
    
    a = sensor_position(point[0], point[1], img.shape[1], img.shape[0])
    print((np.round(a[0]*1000,2), np.round(a[1]*1000,2)),"mm", f"for the {point[2]} colored point.")
    # test = (sensor_position(img.shape[0],img.shape[1],img.shape[0], img.shape[1]))
    # print((np.round(test[0]*1000,2), np.round(test[1]*1000,2)),"mm")
    print(sensor_angle(a[0], a[1], focal_length), "degrees")
    print("")
# plt.plot(1750, 900, 'bo', color='red')
plt.show()


#blue dots height is 18


