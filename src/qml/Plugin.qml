import QtQuick 2.15

// Manifest plugin Omarchy untuk python-tools.
// File ini adalah titik masuk QML. Integrasi nyata dengan layanan Omarchy
// (IPC, pemanggilan backend Python, dan registrasi widget) disesuaikan
// dengan API Omarchy 4 Quattro saat tersedia.

OmarchyPlugin {
    id: plugin
    name: "albarr.python-tools"
    version: "0.1.0"
    description: "Kotak alat Python dasar (PDF, YouTube, pas foto)"

    Component.onCompleted: {
        console.log("Python Tools plugin dimuat")
    }

    // Contoh pencatatan widget yang tersedia (disesuaikan dengan skema Omarchy)
    widgets: [
        "PdfWidget",
        "YouTubeWidget",
        "ImageCropWidget"
    ]
}
