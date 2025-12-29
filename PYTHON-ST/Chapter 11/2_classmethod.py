class rover:
    a=34

    @classmethod          # This is called decorators
    def data(self):
        print(self.a)

b=rover()
b.a=29
b.data()
print(b.a)


