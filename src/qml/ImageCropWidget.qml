import QtQuick 2.15
import QtQuick.Layouts 1.15
import QtQuick.Controls 2.15
import QtQuick.Workerscript 1.15

// Widget crop foto pas foto. Memanggil backend Python melalui proses/WokerScript.
// Integrasi nyata dengan Omarchy IPC disesuaikan dengan API Omarchy 4 Quattro.

Item {
    id: root
    width: 360
    height: 320

    property string inputFile: ""
    property string outputFile: ""
    property double widthCm: 3.0
    property double heightCm: 4.0
    property int dpi: 300
    property string status: "Siap"
    property bool sedangProses: false

    // Contoh WorkerScript untuk pemanggilan backend Python (tidak blocking UI)
    WorkerScript {
        id: cropWorker
        source: "qrc:///python_bridge.js" // Diganti dengan bridge IPC Omarchy saat tersedia
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 16
        spacing: 12

        Text { text: "Crop Foto Pas Foto"; font.bold: true; font.pointSize: 14 }

        RowLayout {
            Text { text: "Input: "; Layout.preferredWidth: 60 }
            TextField {
                text: root.inputFile
                placeholderText: "pilih foto.jpg..."
                Layout.fillWidth: true
                readOnly: true
            }
            Button {
                text: "Browse"
                enabled: !root.sedangProses
                onClicked: {
                    // TODO: puka file dialog Omarchy, tetapkan root.inputFile
                    console.log("Browse input file")
                }
            }
        }

        RowLayout {
            Text { text: "Output: "; Layout.preferredWidth: 60 }
            TextField {
                text: root.outputFile
                placeholderText: "pasfoto.jpg"
                Layout.fillWidth: true
                readOnly: true
            }
        }

        GridLayout {
            columns: 2
            columnSpacing: 8
            rowSpacing: 8

            Text { text: "Lebar (cm):" }
            SpinBox {
                value: root.widthCm
                from: 1
                to: 10
                decimals: 1
                onValueChanged: root.widthCm = value
                enabled: !root.sedangProses
                Layout.fillWidth: true
            }

            Text { text: "Tinggi (cm):" }
            SpinBox {
                value: root.heightCm
                from: 1
                to: 10
                decimals: 1
                onValueChanged: root.heightCm = value
                enabled: !root.sedangProses
                Layout.fillWidth: true
            }

            Text { text: "DPI:" }
            SpinBox {
                value: root.dpi
                from: 72
                to: 1200
                onValueChanged: root.dpi = value
                enabled: !root.sedangProses
                Layout.fillWidth: true
            }
        }

        Text {
            text: root.status
            color: root.sedangProses ? "#ffa500" : "#ffffff"
            font.italic: true
            wrapMode: Text.WordWrap
        }

        Button {
            text: root.sedangProses ? "Proses..." : "Crop"
            Layout.alignment: Qt.AlignHCenter
            enabled: root.inputFile.length > 0
                && root.outputFile.length > 0
                && !root.sedangProses
            onClicked: {
                // Bangun perintah backend Python
                var cmd = [
                    "python", "src/python/main.py",
                    "crop",
                    "--input", root.inputFile,
                    "--output", root.outputFile,
                    "--width", root.widthCm.toString(),
                    "--height", root.heightCm.toString(),
                    "--dpi", root.dpi.toString()
                ];

                root.status = "Sedang memproses..."
                root.sedangProses = true

                // TODO: Ganti baris bawah dengan pemanggilan IPC Omarchy yang sebenarnya
                // Contoh konsep (hanya ilustrasi):
                // OmarchyIPC.spawn("python-tools", cmd, function(result) {
                //     root.status = result.success ? "Selesai" : "Gagal: " + result.error;
                //     root.sedangProses = false;
                // });

                // Simulasi untuk demonstrasi (hapus saat integrasi nyata):
                console.log("Menjalankan:", cmd.join(" "))
                root.status = "Perintah siap dijalankan via IPC"
                root.sedangProses = false
            }
        }
    }
}
