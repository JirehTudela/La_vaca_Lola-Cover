from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

audio_pista = AudioFileClip("La-vaca-Lola_Shrek.wav") 

secuencia_tiempos = [
    ("vaca.png", 1.0), 
    ("vacaA.png", 0.3), # la
    ("vacaV.png", 0.2), # v
    ("vacaA.png", 0.2), # a
    ("vacaCa.png", 0.3), # ca
    ("vacaO.png", 0.3), # lo
    ("vacaA.png", 0.3), # la
    ("vacaA.png", 0.3), # la
    ("vacaV.png", 0.2), # v
    ("vacaA.png", 0.2), # a
    ("vacaCa.png", 0.3), # ca
    ("vacaO.png", 0.5), # lo
    ("vacaA.png", 0.5), # la

    ("vacaCa.png", 0.3), # tie
    ("vacaCa.png", 0.3), # ne
    ("vacaA.png", 0.3), # ca
    ("vacaCa.png", 0.3), # be
    ("vacaA.png", 0.3), # za
    ("vacaCa.png", 0.3), # y
    ("vacaCa.png", 0.2), # tie
    ("vacaCa.png", 0.3), # ne
    ("vacaO.png", 0.3), # co
    ("vacaA.png", 0.3), # la
    
    ("vaca.png", 0.6), #respiro

    ("vacaA.png", 0.3), # la
    ("vacaV.png", 0.2), # v
    ("vacaA.png", 0.2), # a
    ("vacaCa.png", 0.3), # ca
    ("vacaO.png", 0.3), # lo
    ("vacaA.png", 0.3), # la
    ("vacaA.png", 0.3), # la
    ("vacaV.png", 0.2), # v
    ("vacaA.png", 0.2), # a
    ("vacaCa.png", 0.3), # ca
    ("vacaO.png", 0.5), # lo
    ("vacaA.png", 0.5), # la

    ("vacaCa.png", 0.3), # tie
    ("vacaCa.png", 0.3), # ne
    ("vacaA.png", 0.3), # ca
    ("vacaCa.png", 0.3), # be
    ("vacaA.png", 0.3), # za
    ("vacaCa.png", 0.3), # y
    ("vacaCa.png", 0.2), # tie
    ("vacaCa.png", 0.3), # ne
    ("vacaO.png", 0.3), # co
    ("vacaA.png", 0.3), # la

    ("vaca.png", 0.3), # respiro
    ("vacaCa.png", 0.3), # y
    ("vacaA.png", 0.3), # ha
    ("vacaCa.png", 0.3), # ce
    ("vacaU.png", 1.0), # mu
    
    ("vaca.png", 2.0), 
    ("vacaA.png", 0.3), # la
    ("vacaV.png", 0.2), # v
    ("vacaA.png", 0.2), # a
    ("vacaCa.png", 0.3), # ca
    ("vacaO.png", 0.3), # lo
    ("vacaA.png", 0.3), # la
    ("vacaA.png", 0.3), # la
    ("vacaV.png", 0.2), # v
    ("vacaA.png", 0.2), # a
    ("vacaCa.png", 0.3), # ca
    ("vacaO.png", 0.5), # lo
    ("vacaA.png", 0.5), # la

    ("vacaCa.png", 0.3), # tie
    ("vacaCa.png", 0.3), # ne
    ("vacaA.png", 0.3), # ca
    ("vacaCa.png", 0.3), # be
    ("vacaA.png", 0.3), # za
    ("vacaCa.png", 0.3), # y
    ("vacaCa.png", 0.2), # tie
    ("vacaCa.png", 0.3), # ne
    ("vacaO.png", 0.3), # co
    ("vacaA.png", 0.3), # la
    
    ("vaca.png", 0.6), #respiro

    ("vacaA.png", 0.3), # la
    ("vacaV.png", 0.2), # v
    ("vacaA.png", 0.2), # a
    ("vacaCa.png", 0.3), # ca
    ("vacaO.png", 0.3), # lo
    ("vacaA.png", 0.3), # la
    ("vacaA.png", 0.3), # la
    ("vacaV.png", 0.2), # v
    ("vacaA.png", 0.2), # a
    ("vacaCa.png", 0.3), # ca
    ("vacaO.png", 0.5), # lo
    ("vacaA.png", 0.5), # la

    ("vacaCa.png", 0.3), # tie
    ("vacaCa.png", 0.3), # ne
    ("vacaA.png", 0.3), # ca
    ("vacaCa.png", 0.3), # be
    ("vacaA.png", 0.3), # za
    ("vacaCa.png", 0.3), # y
    ("vacaCa.png", 0.2), # tie
    ("vacaCa.png", 0.3), # ne
    ("vacaO.png", 0.3), # co
    ("vacaA.png", 0.3), # la

    ("vaca.png", 0.3), # respiro
    ("vacaCa.png", 0.3), # y
    ("vacaA.png", 0.3), # ha
    ("vacaCa.png", 0.3), # ce
    ("vacaU.png", 1.0) # mu
]

clips_de_video = []

for imagen, duracion in secuencia_tiempos:
    clip = ImageClip(imagen).with_duration(duracion)
    clips_de_video.append(clip)

video_final = concatenate_videoclips(clips_de_video, method="compose")

video_final = video_final.with_audio(audio_pista)

print("Renderizando el video...")
video_final.write_videofile("mi_pelicula.mp4", fps=24, codec="libx264", audio_codec="aac")

print("¡Producción completada!")