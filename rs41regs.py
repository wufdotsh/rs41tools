def rs41regs(f):
    a=(f>=416)*32
    b=1+(1<a)
    a+=int(f/b*3/26-24)
    c=round((f/(26/3*b)-(a&31)-24)*64000)
    return f"{a:02X}",f"{c>>8:02X}",f"{c&255:02X}"

reg75,reg76,reg77=rs41regs(433.5)

print(f"0x75: {reg75}")
print(f"0x76: {reg76}")
print(f"0x77: {reg77}")