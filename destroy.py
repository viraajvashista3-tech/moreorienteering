class employ:
    def __del__(self):
        print("This has been destroyed")
object = employ()
del object