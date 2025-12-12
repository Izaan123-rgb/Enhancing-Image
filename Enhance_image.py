import requests
from PIL import Image,ImageEnhance,ImageFilter
from io import BytesIO
from config import HF_API_KEY

def generate_image(prompt):
    api_url="https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers={"Authorization":f"Bearer {HF_API_KEY}"}
    payload={"inputs":prompt}

    response=requests.post(api_url,headers=headers,json=payload)
    if response.status_code==200:
        image=Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception(f"Request failed with status code {response.status_code}")

def post_procces_image(image):
    enhancer=ImageEnhance.Brightness(image)
    bright_image=enhancer.enhance(1.2)
    enhancer=ImageEnhance.Contrast(bright_image)
    contrast_image=enhancer.enhance(1.2)

    soft_focus_image=contrast_image.filter(ImgaeFilter.GaussianBlur(radius=2))
    return soft_focus_image

def main():
    print("Welcome to post processing magic workshop!")
    while True:
        user_input=input("Enter description for the image or type exit to quit").strip()
        if user_input.lower()=="exit":
            print("Good bye!")
            break
        try:
            print("Generating Image...")
            image=generate_image(user_input)
            print("Apply post processing effect")
            processed_image=post_procces_image(image)
            processed_image.show()
            save_option=input("So do you want to save the image yes/or?")
            if save_option=="yes":
                file_name=input("Enter the file name without extension").strip()
                processed_image.save(f"{file_name}.png")
                print("Image saved")
            print("-"*80)
        except Exception as e:
            print("An Error has occured", e)

if __name__=="__main__":
    main()