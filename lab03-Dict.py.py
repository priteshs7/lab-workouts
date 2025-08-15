"""
countries = {"India":"New Delhi"}

countries = {1 :"New Delhi"}

countries = {"India":True}
print(countries["India"])


empinfo = [1001,"srini","software","chennai"]
d_empinfo = {"empid":100,"empname":"srini","empdes":"software","empcity":"chennai"}

marks = {"english":95,"maths":100,"science":67}
studdata = [{"english":95,"maths":100,"science":98},marks]
studdata.append({"social":90,"Tamil":95})
print(studdata)
"""


countries = {"India": "New Delhi", "USA": "Washington"}

countries["UK"] = "London"

print(list(countries.keys()))
print(list(countries.values()))





studdata = {"stud1": {"english":95,"maths":100,"science":98}, "stud2": {"english":91,"maths":94,"science":92}}

studdata["stud1"]["social"] = "78"
studdata["stud2"]["social"] = "89"

print(studdata)


emp = {1:"a","x":"b",3:"c"}
print(emp)

