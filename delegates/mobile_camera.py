class Camera():
    def take_photo(self):
        print("Camera take photo")

class Mobile:
    def __init__(self):
        self.camera=Camera()
    
    def click_photo(self):
        self.camera.take_photo()
        
m=Mobile()
m.click_photo()