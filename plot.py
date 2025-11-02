import matplotlib.pyplot as plt
import pandas as pd

dates = pd.date_range("2024-01-01", periods=5)
values = [10, 12, 15, 13, 17]

plt.plot(dates, values)
plt.title("Data Over Time")
plt.gcf().autofmt_xdate()  # rotates date labels

# Save the plot image
plt.savefig("plot.png", bbox_inches="tight", dpi=150)

# Show the plot (optional)
plt.show()
