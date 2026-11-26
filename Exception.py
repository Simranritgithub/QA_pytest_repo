testcase="fail"
# if testcase == "fail":
#     # raise Exception("This is a test exception.")
#     pass
# assert testcase == "pass", ("Test case failed as expected.")
#try-catch block to handle the assertion error
try:
    assert testcase== "pass", ("Test case failed as expected.")
except Exception as exc:
    print(f"Caught an assertion error: {(exc).__class__.__name__}")
    print(f"Error message: {exc}")


