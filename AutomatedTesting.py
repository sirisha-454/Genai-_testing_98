def test_division():
    try:
        result = 10 / 0
    except ZeroDivisionError:
        print("Test passesd: Division by zero")
    else:
        print("Test failed: No exception raised for division by zero")
    finally:
        print("Test completed.")  




    test_division()  