import get_data
from aocd import submit
import numpy as np

data = get_data.pull_data(3)
data = [i for i in data.splitlines()]

def power_consumption(data):
    data = [list(i) for i in data]
    data = np.array(data)

    gamma = ""
    epsilon = ""

    for i in range(data.shape[1]):
        column_sum = sum(data[:,i].astype(int))
        
        if column_sum > 500:
            gamma += "1"
            epsilon += "0"
        else:
            gamma += "0"
            epsilon += "1"
    
    #print(gamma)

    gamma_dec = int(gamma, 2)
    epsilon_dec = int(epsilon, 2)

    return gamma_dec * epsilon_dec, gamma, epsilon

def life_support(data):
    data = [list(i) for i in data]
    data = np.array(data)
    length = data.shape[1]
    data_o2 = data
    data_co2 = data
    
    for i in range(length):
        column_sum = sum(data_o2[:, i].astype(int))

        if column_sum >= data_o2.shape[0]/2:
            data_o2 = data_o2[np.where(data_o2[:,i] == "1")]
        
        elif column_sum < data_o2.shape[0]/2:
            data_o2 = data_o2[np.where(data_o2[:,i] == "0")]

        if data_o2.shape[0] == 1:
            o2_rating = data_o2


    for i in range(length):
        column_sum = sum(data_co2[:,i].astype(int))

        if column_sum >= data_co2.shape[0]/2:
            data_co2 = data_co2[np.where(data_co2[:,i] == "0")]
        
        elif column_sum < data_co2.shape[0]/2:
            data_co2 = data_co2[np.where(data_co2[:,i] == "1")]

        if data_co2.shape[0] == 1:
            co2_rating = data_co2
    
    o2_rating = "".join(o2_rating[0].tolist())
    co2_rating = "".join(co2_rating[0].tolist())

    o2_rating = int(o2_rating, 2)
    co2_rating = int(co2_rating, 2)

    return o2_rating * co2_rating

submit(power_consumption(data)[0],
    part="a",
    day=3,
    year=2021)

submit(life_support(data),
    part="b",
    day=3,
    year=2021)