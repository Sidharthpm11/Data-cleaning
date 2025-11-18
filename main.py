import pandas as pd

#import data of hotel booking
df=pd.read_csv("hotel_bookings.csv")



#dropping irrelevent coloumns
df= df.drop(columns=["previous_cancellations"])
df= df.drop(columns=["meal"])


#droping irrelevent data rows. means deleting check out status -cancelled 
indices_to_drop = df[df['reservation_status'] =="Canceled"].index
df.drop(indices_to_drop, inplace=True)




#removing duplicates
df=df.drop_duplicates()


#outlier detection by lead time by hotel booking

df['Zscore']  = (df.lead_time - df.lead_time.mean())/df.lead_time.std()


A=df[(df.Zscore>4)]

# The booking that have Zscore higher than 4. Those bookings take much more lead time.
print(A)