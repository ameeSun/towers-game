class App:
    def __init__(self):
        self.title = "Towers"
        # TODO: fix the symbols situation
        self.symbols ={
           0:'\u00A0',
           1:'1',
           2:'2',
           3:'3',
           4:'4'
        }

    def __str__(self):
        return f"{self.title} {str(self.symbols)}"

if __name__ == "__main__":
    app_info = App()
    print(app_info)
