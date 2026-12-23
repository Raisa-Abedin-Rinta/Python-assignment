class AgeError(Exception): pass

for v in ["abc", "0", "15"]:
    try:
        print(100 / int(v))
        if int(v) < 18: raise AgeError("Underage")
    except (ValueError, ZeroDivisionError, AgeError) as e:
        print(e)
