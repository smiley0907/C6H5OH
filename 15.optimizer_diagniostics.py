# CELL 15: Display optimizer diagnostics

def inspect_optimizer(result, circuit_name):

    print("\n" + "=" * 45)

    print(circuit_name)

    print("=" * 45)

    print("Success:", result.success)

    print("Message:", result.message)

    print("Function evaluations:", result.get("nfev"))

    print("Final objective energy:", result.fun)


inspect_optimizer(minimal_result, "Minimal Circuit")

inspect_optimizer(extended_result, "Extended Circuit")
