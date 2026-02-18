import numpy

# 1. Membaca koefisien polinomial P
# input().split() mengambil angka-angka dalam satu baris, lalu diubah ke float
coefficients = list(map(float, input().split()))

# 2. Membaca nilai x
x = float(input())

# 3. Menghitung nilai polinomial pada titik x
# numpy.polyval(p, x) akan menghitung hasil akhirnya
result = numpy.polyval(coefficients, x)

# 4. Cetak hasil
print(result)
