import streamlit as st
class Singer():
    def __init__(self, name, nos, ns, gt, anh):
        self.name = name
        self.noi_sinh = nos
        self.ngay_sinh = ns
        self.gioi_thieu = gt
        self.anh = anh
        self.bai_hat = []
class Song():
    def __init__(self, name, link, loai):
        self.name = name
        self.link = link
        self.loai = loai
ca_si = Singer(name='John',
               nos='Vietnam',
               ns='2022',
               gt='ko phai la animal',
               anh='screenshot_1755682341.png')
bai_hat1 = Song(name='Close to me',
                link='close to me low quality.mp3',
                loai='audio')
bai_hat2 = Song(name='Close to me',
                link='close to me low quality.mp4',
                loai='video')
st.image(image = 'screenshot_1755682341.png',
         caption = "this is not an animal",
         use_container_width=True)
st.write("lobster meat")
st.audio("close to me low quality.mp3")
st.video("close to me low quality.mp4")