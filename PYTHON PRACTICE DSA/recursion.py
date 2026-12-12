#  print priya 5 times by recursion?
# head  recursion
def func(count=0):
    if count ==5:
        return
    print("priya")
    func(count + 1)
func()