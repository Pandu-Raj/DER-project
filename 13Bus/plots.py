import pandas as pd

# File path (adjust to your actual CSV location)


# Base voltage (line-to-neutral) for 4.16 kV level
base_voltage = 2400  # 4.16 kV / sqrt(3)

# Load the CSV file
data = pd.read_csv('IEEE13Nodeckt_Mon_volt_671_no_ev_1.csv')

# Convert voltages to pu
V1_pu = data[' V1'] / base_voltage
V2_pu = data[' V2'] / base_voltage
V3_pu = data[' V3'] / base_voltage

print(V1_pu)



