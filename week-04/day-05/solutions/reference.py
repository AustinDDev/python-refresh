import matplotlib.pyplot as plt
def plot_categories(frame):
    _,ax=plt.subplots()
    counts=frame['category'].value_counts().sort_index()
    ax.bar(counts.index,counts.values)
    ax.set(xlabel='Category',ylabel='Ticket count',title='Tickets by category')
    return ax
