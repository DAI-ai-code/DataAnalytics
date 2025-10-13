# n = 6, k = 4, p = 100 - 75 = 25% = 0.25

from scipy.stats import binom
probab = binom.pmf(k=4, n=6, p=0.25)
print("probability that of six patients, four will recover: {:.3f}, in percentage = {:.3f}%".format(probab, probab*100))

print(binom.pmf(k=3, n=4, p=0.8)+binom.pmf(k=4, n=4, p=0.8),'a')
print(binom.pmf(k=1, n=4, p=0.8) + binom.pmf(k=4, n=4, p=0.2), 'b')