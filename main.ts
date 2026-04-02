input.onButtonPressed(Button.A, function () {
    Recording = true
    basic.showIcon(IconNames.Yes)
})
input.onButtonPressed(Button.AB, function () {
    datalogger.deleteLog()
    basic.showIcon(IconNames.TShirt)
    datalogger.setColumnTitles(
    "Temperature ",
    "Light"
    )
})
input.onButtonPressed(Button.B, function () {
    Recording = false
    basic.showIcon(IconNames.No)
})
let Recording = false
datalogger.setColumnTitles(
"Temperature ",
"Light"
)
basic.forever(function () {
    if (Recording) {
        datalogger.log(
        datalogger.createCV("Temperature ", input.temperature()),
        datalogger.createCV("Light", input.lightLevel())
        )
        basic.pause(1000)
    }
})
