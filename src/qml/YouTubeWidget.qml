import QtQuick 2.15
import QtQuick.Layouts 1.15
import QtQuick.Controls 2.15

// Widget unduhan YouTube. URL dikirim ke backend yt-dlp melalui proses Python.

Item {
    id: root
    width: 360
    height: 220

    property string url: ""
    property string outputDir: "./downloads"

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 16
        spacing: 12

        Text { text: "Unduh YouTube"; font.bold: true; font.pointSize: 14 }

        TextField {
            text: root.url
            placeholderText: "https://youtube.com/watch?v=..."
            Layout.fillWidth: true
            onTextChanged: root.url = text
        }

        RowLayout {
            Text { text: "Folder: "; Layout.preferredWidth: 60 }
            TextField {
                text: root.outputDir
                placeholderText: "./downloads"
                Layout.fillWidth: true
                readOnly: true
            }
            Button {
                text: "Pilih"
                onClicked: {
                    // TODO: buka folder dialog
                }
            }
        }

        Button {
            text: "Unduh"
            Layout.alignment: Qt.AlignHCenter
            enabled: root.url.length > 0
            onClicked: {
                // TODO: panggil backend Python:
                // python-tools youtube --url <url> --output <outputDir>
                console.log("Mengunduh YouTube:", root.url)
            }
        }
    }
}
