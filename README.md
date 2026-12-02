# API Manajemen Inventaris Apotek

## Identitas Mahasiswa
- Nama  : Dila Andriani
- NPM   : 2371020067
- Kelas : 7A
- Kelompok : 7 (Tujuh)

## Tautan
- Repositori GitHub : https://github.com/dilaandriani178-png/inventaris-apotek-api.git
- Video Tutorial    : https://drive.google.com/drive/folders/14_GRLUCdzGkLWzA3pA8rJYg-80J7XHmr?usp=sharing

## Deskripsi
REST API sederhana untuk mengelola data obat apotek (tambah, lihat, ubah, hapus)
menggunakan Python dan Flask, dengan penerapan OOP (Encapsulation, Inheritance,
Polymorphism) dan dikemas dalam Docker. Setiap obat memiliki tanggal kedaluwarsa,
dan obat resep memiliki informasi dosis.

## Endpoint
| Method | Endpoint | Fungsi |
|---|---|---|
| GET | /obat | Daftar obat |
| GET | /obat/<id> | Detail obat |
| POST | /obat | Tambah obat |
| PUT | /obat/<id> | Ubah obat |
| DELETE | /obat/<id> | Hapus obat |

## Cara Menjalankan
    docker build -t inventaris-apotek-api .
    docker run -p 5000:5000 inventaris-apotek-api

Akses di http://localhost:5000/obat