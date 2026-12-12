n = int(input("Enter the number of terms: "))

previous_num = 0

for current_num in range(n):
    sum = current_num + previous_num
    print("Current Number:", current_num,
          "Previous Number:", previous_num,
          "Sum:", sum)

    previous_num = current_num