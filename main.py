def on_button_pressed_a():
    global Recording
    Recording = True
    basic.show_icon(IconNames.YES)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    datalogger.delete_log()
    basic.show_icon(IconNames.TSHIRT)
    datalogger.set_column_titles("Temperature ", "Light")
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    global Recording
    Recording = False
    basic.show_icon(IconNames.NO)
input.on_button_pressed(Button.B, on_button_pressed_b)

Recording = False
datalogger.set_column_titles("Temperature ", "Light")

def on_forever():
    if Recording:
        datalogger.log(datalogger.create_cv("Temperature ", input.temperature()),
            datalogger.create_cv("Light", input.light_level()))
        basic.pause(1000)
basic.forever(on_forever)
