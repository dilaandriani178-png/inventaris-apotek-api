class Obat:
    def __init__(self, id, nama, harga, stok, kedaluwarsa):
        self.id = id
        self.nama = nama
        self.harga = harga
        self.kedaluwarsa = kedaluwarsa
        self.__stok = stok            # Encapsulation: atribut private

    @property
    def stok(self):
        return self.__stok

    def set_stok(self, jumlah):
        if jumlah < 0:
            raise ValueError("Stok tidak boleh negatif")
        self.__stok = jumlah

    def tambah_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari 0")
        self.__stok += jumlah

    def kurangi_stok(self, jumlah):
        if jumlah > self.__stok:
            raise ValueError("Stok tidak mencukupi")
        self.__stok -= jumlah

    def info(self):
        return {"id": self.id, "nama": self.nama, "harga": self.harga,
                "stok": self.__stok, "kedaluwarsa": self.kedaluwarsa,
                "jenis": "Obat Bebas"}

class ObatResep(Obat):                # Inheritance
    def __init__(self, id, nama, harga, stok, kedaluwarsa, dosis):
        super().__init__(id, nama, harga, stok, kedaluwarsa)
        self.dosis = dosis

    def info(self):                   # Polymorphism: override method
        data = super().info()
        data["jenis"] = "Obat Resep"
        data["dosis"] = self.dosis
        return data