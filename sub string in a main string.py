
def sub_string(substring, mainstring):
    if substring in mainstring:
        print(F"{substring} is present in {mainstring}")
    else:
        print(F"{substring} is not present in {mainstring}")
sub_string("New", "NewYork")