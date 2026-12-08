# raw_response = "+6.012E+00 VDC, +4.998E+00 VDC, +5.005E+00 VDC, +3.989E+00 VDC, +5.010E+00 VDC"

# split_data = raw_response.split(",")

# voltages = []

# for item in split_data:

#     clean_data = float(item.replace("VDC", "").strip())

#     voltages.append(clean_data)

# # average voltage calculation
# average_voltage = sum(voltages)/len(voltages)

# print(average_voltage)

# max_tol = 5 * 1.015

# min_tol = 5 - (5*0.015)

# for index, voltage in enumerate(voltages, start =1):

#     if voltage > max_tol or voltage < min_tol:

#         print (f"Sample [{index}] voltage outside the tol limit {voltage} V" )

# # peak to peak voltage calculation

# pk_to_pk = max(voltages) - min(voltages)

# print(f"peak_to_peak {pk_to_pk:.3f} V")

# code for voltage sweep from a supply

load = 100 # load resistor in Ohm

data_pair = {}

for step in range(10, 55, 5):

    voltage = step/10.0

    current = (voltage/load)*1000

    data_pair[voltage] = current

    if current >= 40.0:
        break

print(data_pair)



    

    



