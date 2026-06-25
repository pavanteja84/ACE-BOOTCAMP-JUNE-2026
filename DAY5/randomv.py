import numpy as np
ran=np.random.default_rng()
laptops=np.array(["HP","Lenovo","Dell","MacAir","Toshiba"])
ran.shuffle(laptops)
print(laptops)
print(ran.choice(laptops))