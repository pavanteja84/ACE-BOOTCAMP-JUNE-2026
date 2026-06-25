import pandas as pd
students={ 
    "Name":['Senses','ACE','Believe','Hawlet','Luffy'],
    "RollNo":[123098,123099,123100,123101,123102],
    "Branch":['Robotics','Mechetronics','Digital Teining','GlassMaking','Professor'],
    "City":['C_ABC','C_BCD','C_ABC','C_PQR','C_KLM']
}
dframe=pd.DataFrame(students)
print(dframe.iloc[:3])
