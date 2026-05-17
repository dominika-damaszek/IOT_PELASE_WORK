from logging import setLogRecordFactory
#NOAH THESE COMMENTS ARE FOR YOU :)


import customtkinter
from PIL import Image

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        # You need your individual files here
        def heart_measure():
            print('Heart measuring initiated')
            # with open() as file: # PUT YOUR HEART MEASURING FILE HERE
            #     exec(file.read())

        def air_measure():
            print('Air measuring initiated')
            # with open() as file: # PUT YOUR AIR MEASURING FILE HERE
            #     exec(file.read())

        def temp_measure():
            print('Temperature measuring initiated')
            # with open() as file: # PUT YOUR TEMPERATURE MEASURING FILE HERE
            #     exec(file.read())

        self.title("Bootleg_baymax")
        self.after(0, lambda:self.state('zoomed'))
        self.smile_image = Image.open("Assets/smile.png")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.main_image = customtkinter.CTkImage(light_image=self.smile_image, dark_image=self.smile_image, size=(400, 450))

        self.image_label = customtkinter.CTkLabel(self, text="", image=self.main_image)
        self.image_label.grid(row=0, column=0, sticky="nsew")

        self.image_label.grid_rowconfigure(0, weight=1)
        self.image_label.grid_columnconfigure((0, 1, 2), weight=1)

        button_heart = customtkinter.CTkButton(self.image_label, text="Measure\nheartbeat", command=heart_measure)
        button_temp = customtkinter.CTkButton(self.image_label, text="Measure\ntemperature", command=temp_measure)
        button_air = customtkinter.CTkButton(self.image_label, text="Measure\nair\nquality", command=air_measure)

        button_heart.place(relx=0.2, rely=0.7, anchor="center")
        button_heart.configure(fg_color="white", bg_color="transparent", border_width=2, border_color="black", hover=True, hover_color="#E6F0FF", width=120, height=120, corner_radius=0, text_color="black", border_spacing=10, font=("Arial", 20))
        button_temp.place(relx=0.5, rely=0.7, anchor="center")
        button_temp.configure(fg_color="white", bg_color="transparent", border_width=2, border_color="black",
                               hover=True, hover_color="#E6F0FF", width=120, height=120, corner_radius=0,
                               text_color="black", border_spacing=10, font=("Arial", 20))
        button_air.place(relx=0.8, rely=0.7, anchor="center")
        button_air.configure(fg_color="white", bg_color="transparent", border_width=2, border_color="black",
                               hover=True, hover_color="#E6F0FF", width=120, height=120, corner_radius=0,
                               text_color="black", border_spacing=10, font=("Arial", 20))

        self.resize_timer = None
        self.bind("<Configure>", self.resize_image)

    def resize_image(self, event):
        if event.widget == self:
            if self.resize_timer is not None:
                self.after_cancel(self.resize_timer)
            self.resize_timer = self.after(100, self.perform_resize_image, event.width, event.height)

    def perform_resize_image(self, width, height):
        if width > 50 and height > 50:
            self.main_image.configure(size=((width * 0.9), (height * 0.9)))
            self.image_label.configure(image=self.main_image)



if __name__ == "__main__":
    app = App()
    app.mainloop()