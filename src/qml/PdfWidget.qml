import QtQuick 2.15
import QtQuick.Layouts 1.15
import QtQuick.Controls 2.15

// Widget kompres PDF. Tombol "Proses" adalah contoh;
// hubungkan ke backend Python melalui IPC/proses sesuai API Omarchy.

Item {
    id: root
    width: 360
    height: 240

    property string inputFile: ""
    property string outputFile: ""
    property int quality: 70

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 16
        spacing: 12

        Text { text: "Kompres PDF"; font.bold: true; font.pointSize: 14 }

        RowLayout {
            Text { text: "Input: "; Layout.preferredWidth: 60 }
            TextField {
                text: root.inputFile
                placeholderText: "pilih file PDF..."
                Layout.fillWidth: true
                readOnly: true
            }
            Button {
                text: "Browse"
                onClicked: {
                    // TODO: puka file dialog dan tetapkan root.inputFile
                }
            }
        }

        RowLayout {
            Text { text: "Output: "; Layout.preferredWidth: 60 }
            TextField {
                text: root.outputFile
                placeholderText: "hasil.pdf"
                Layout.fillWidth: true
                readOnly: true
            }
        }

        RowLayout {
            Text { text: "Kualitas: "; Layout.preferredWidth: 60 }
            Slider {
                value: root.quality
                from: 1
                to: 100
                Layout.fillWidth: true
                onValueChanged: root.quality = value
            }
            Text { text: root.quality.toString() }
        }

        Button {
            text: "Proses"
            Layout.alignment: Qt.AlignHCenter
            onClicked: {
                // TODO: panggil backend Python:
                // python-tools pdf --input <inputFile> --output <outputFile> --quality <quality>
                console.log("Memproses PDF:", root.inputFile, "->", root.outputFile)
            }
        }
    }
}
