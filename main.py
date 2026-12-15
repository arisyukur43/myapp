
import json
import urllib.request
import urllib.parse
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.metrics import dp

# ISI DENGAN DATA PROJECT SUPABASE
SUPABASE_URL = "https://nhftwbmqkhisdawbyyyp.supabase.co"
SUPABASE_KEY = "sb_publishable_64xbtQjpGeY14eaTqKW5XQ_sztUSjJa"

def ambil_data(tabel):
    if tabel not in (
        "announcements",
        "village_news",
        "village_agenda"
    ):
        return None

    urutan = (
        "event_date.asc"
        if tabel == "village_agenda"
        else "created_at.desc"
    )

    url = (
        SUPABASE_URL.rstrip("/")
        + "/rest/v1/" + tabel
        + "?select=*&is_published=eq.true&order=" + urutan
    )

    req = urllib.request.Request(
        url,
        headers={
            "apikey": SUPABASE_KEY
        }
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            return json.loads(
                response.read().decode("utf-8")
            )
    except Exception as e:
        print("Kesalahan Supabase:", e)
        return None

class Halaman(Screen):
    pass


class SiapDesaApp(App):

    def build(self):
        self.title = "SIAP DESA GUMANANO"
        self.sm = ScreenManager()

        self.sm.add_widget(self.buat_beranda())
        self.sm.add_widget(self.buat_daftar(
            "pengumuman", "Pengumuman Desa", "announcements"
        ))
        self.sm.add_widget(self.buat_daftar(
            "berita", "Berita Desa", "village_news"
        ))
        self.sm.add_widget(self.buat_daftar(
            "agenda", "Agenda Desa", "village_agenda"
        ))
        self.sm.add_widget(self.buat_profil())
        self.sm.add_widget(self.buat_tentang())

        return self.sm

    def label(self, text, size=16, color=(0.12, 0.2, 0.16, 1)):
        return Label(
            text=text,
            font_size=dp(size),
            color=color,
            halign="left",
            valign="middle",
            size_hint_y=None,
            height=dp(48),
            text_size=(None, None)
        )

    def tombol(self, text, callback):
        btn = Button(
            text=text,
            size_hint_y=None,
            height=dp(52),
            background_normal="",
            background_color=(0.08, 0.39, 0.25, 1),
            color=(1, 1, 1, 1)
        )
        btn.bind(on_release=callback)
        return btn

    def halaman_dasar(self, nama, judul):
        screen = Halaman(name=nama)
        layout = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10)
        )

        header = Label(
            text=judul,
            size_hint_y=None,
            height=dp(65),
            font_size=dp(22),
            bold=True,
            color=(0.05, 0.35, 0.22, 1)
        )
        layout.add_widget(header)
        screen.add_widget(layout)
        return screen, layout

    def buat_beranda(self):
        screen, layout = self.halaman_dasar(
            "beranda", "SIAP DESA GUMANANO"
        )

        layout.add_widget(self.label(
            "Sistem Informasi dan Pelayanan Desa",
            15
        ))

        layout.add_widget(self.label(
            "Selamat Datang di Desa Gumanano",
            19
        ))

        menu = [
            ("Pengumuman Desa", "pengumuman"),
            ("Berita Desa", "berita"),
            ("Agenda Kegiatan", "agenda"),
            ("Profil Desa", "profil"),
            ("Tentang Aplikasi", "tentang")
        ]

        for teks, tujuan in menu:
            layout.add_widget(self.tombol(
                teks,
                lambda instance, t=tujuan:
                    self.pindah(t)
            ))

        layout.add_widget(self.label(
            "ARISYUKUR HAIRUL | NIM: 242231137",
            12
        ))

        return screen

    def buat_daftar(self, nama, judul, tabel):
        screen, layout = self.halaman_dasar(nama, judul)

        scroll = ScrollView()
        isi = BoxLayout(
            orientation="vertical",
            spacing=dp(10),
            size_hint_y=None
        )
        isi.bind(minimum_height=isi.setter("height"))

        pesan = Label(
            text="Tekan tombol Muat Data untuk mengambil data.",
            size_hint_y=None,
            height=dp(70),
            color=(0.15, 0.2, 0.17, 1)
        )
        isi.add_widget(pesan)

        def muat_data(instance):
            isi.clear_widgets()
            data = ambil_data(tabel)

            if data is None:
                hasil = "Tidak dapat terhubung ke server."
                isi.add_widget(self.label(hasil))
                return

            if not data:
                isi.add_widget(self.label("Belum ada data tersedia."))
                return

            for item in data:
                judul_item = item.get("title", "Tanpa Judul")
                isi.add_widget(self.label(judul_item, 18))
                isi.add_widget(self.label(
                    item.get("content")
                    or item.get("description")
                    or "Tidak ada keterangan.",
                    14
                ))

        btn = self.tombol("Muat Data", muat_data)
        layout.add_widget(btn)

        scroll.add_widget(isi)
        layout.add_widget(scroll)
        layout.add_widget(self.tombol(
            "Kembali ke Beranda",
            lambda instance: self.pindah("beranda")
        ))

        return screen

    def buat_profil(self):
        screen, layout = self.halaman_dasar(
            "profil", "PROFIL DESA"
        )

        informasi = [
            "Desa: Gumanano",
            "Informasi wilayah: Silakan lengkapi.",
            "Visi dan misi: Silakan lengkapi.",
            "Potensi desa: Silakan lengkapi."
        ]

        for item in informasi:
            layout.add_widget(self.label(item))

        layout.add_widget(self.tombol(
            "Kembali",
            lambda instance: self.pindah("beranda")
        ))
        return screen

    def buat_tentang(self):
        screen, layout = self.halaman_dasar(
            "tentang", "TENTANG APLIKASI"
        )

        layout.add_widget(self.label(
            "SIAP DESA GUMANANO", 21
        ))
        layout.add_widget(self.label(
            "Aplikasi informasi dan pelayanan desa."
        ))
        layout.add_widget(self.label(
            "Dikembangkan oleh:"
        ))
        layout.add_widget(self.label(
            "ARISYUKUR HAIRUL", 19
        ))
        layout.add_widget(self.label(
            "NIM: 242231137"
        ))
        layout.add_widget(self.tombol(
            "Kembali",
            lambda instance: self.pindah("beranda")
        ))
        return screen

    def pindah(self, tujuan):
        self.sm.current = tujuan


if __name__ == "__main__":
    SiapDesaApp().run()
