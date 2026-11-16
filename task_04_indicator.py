
def show_progress(progress):
    if progress < 0:
        progress = 0
    elif progress > 100:
        progress = 100

    print(f"Выполнение: {progress}%")

    bar_length = 20
    filled = int(bar_length * progress / 100)
    bar = "█" * filled + "░" * (bar_length - filled)

    print(f"[{bar}]")


show_progress(25)
show_progress(50)
show_progress(75)
show_progress(100)