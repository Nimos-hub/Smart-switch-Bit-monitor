switch_value=45

def show_bits(number):
    return bin(number)[2:]
print("Number:",switch_value)
print("Binary form:",show_bits(switch_value))

#SET BITS AND ZERO BITS
binary=show_bits(switch_value)
zero_bits=binary.count("0")
set_bits=binary.count("1")

print("ON switches:",set_bits)
print("OFF switches:",zero_bits)

#COUNTING SET BITS

count=0
temp=set_bits
while temp:
    if temp&1==1:
        count+=1
    temp>>=1

print("The number of set bits is:",count)

#THE FIRST SET BIT.
position=1

while temp>0:
    if temp&1==1:
        break
        position=position+1
    temp=temp>>1
print("Position of first set bit:",position)

#BUILDING A BIT MASK
for j in range(8):
    mask= 1<<j
    print("Bit:",j,"Mask:",mask,"Binary:",show_bits(mask))

#CHECK IF THE N'TH BIT IS A SET.
switch_names = [
    "kitchen",
    "Dinnning",
    "Fridge",
    "Living room",
    "Bedroom",
    "Toilet"
]

for i in range(6):
    mask = 1 << i

    if switch_value & mask:
        print("Bit", i, "-", switch_names[i], "is ON")
    else:
        print("Bit", i, "-", switch_names[i], "is OFF")


