import get_data
from aocd import submit
import numpy as np

data = get_data.pull_data(5)
data = data.splitlines()

def convert_data(input_line):
    start = input_line.split()[0].split(",")
    start = list(map(int, start))
    end = input_line.split()[2].split(",")
    end = list(map(int, end))
    return start, end

coordinates = np.array(list(map(convert_data, data)))
coordinates = coordinates.reshape(int(len(coordinates)), 4)
max_x = max(np.amax(coordinates[:,0]), np.amax(coordinates[:,2]))
max_y = max(np.amax(coordinates[:,1]), np.amax(coordinates[0:,3]))

class matrix:
    def __init__(self):
        self.points = np.empty([max_y + 1, max_x + 1])

    def add_line(self, coordinate):
        sx = min(coordinate[0], coordinate[2])
        ex = max(coordinate[0], coordinate[2])
        sy = min(coordinate[1], coordinate[3])
        ey = max(coordinate[1], coordinate[3])
        
        if ex - sx == 0:
            self.points[sy:ey + 1, sx] += 1

        if ey - sy == 0:
            self.points[sy, sx:ex + 1] += 1
            
    def add_diag(self, coordinate):
        sx = coordinate[0]
        ex = coordinate[2]
        sy = coordinate[1]
        ey = coordinate[3]
        
        if (ex - sx != 0) and (ey - sy != 0):
            step_x = np.sign(ex - sx)
            step_y = np.sign(ey - sy)

            x = [i for i in range(sx, ex + step_x, step_x)]
            y = [i for i in range(sy, ey + step_y, step_y)]
        
            for i in range(len(x)):
                self.points[y[i], x[i]] += 1


    def point_overlap(self):
        return np.count_nonzero(self.points > 1)

matrix_a = matrix()
for idx, i in enumerate(coordinates):
    matrix_a.add_line(coordinates[idx])

a = matrix_a.point_overlap()

matrix_b = matrix()
for idx, i in enumerate(coordinates):
    matrix_b.add_line(coordinates[idx])
    matrix_b.add_diag(coordinates[idx])

b = matrix_b.point_overlap()

submit(a,
    part="a",
    day=5,
    year=2021)

submit(b,
    part="b",
    day=5,
    year=2021)