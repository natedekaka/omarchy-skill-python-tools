import QtQuick 2.15
import QtQuick.Layouts 1.15

// Titik masuk antarmuka utama (opsional). Widget masing-masing dapat
// dipanggil secara terpisah dari bar atau panel Omarchy.

Item {
    width: 400
    height: 300

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 16

        Text {
            text: "Omarchy Python Tools"
            font.pointSize: 18
            font.bold: true
        }

        Text {
            text: "Pilih widget dari bar Omarchy untuk memulai tugas."
            wrapMode: Text.WordWrap
        }
    }
}
