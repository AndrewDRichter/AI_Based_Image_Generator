from openai import OpenAI
from decouple import config
import base64

client = OpenAI(
    api_key=config('OPEN_AI_API_KEY', cast=str)
)

def image_generator(filename: str = 'generated_image', description = None):
    
    if description is None:
        return False

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=f"{description}",
        tools=[{"type": "image_generation"}],
    )

    # Save the image to a file
    image_data = [output.result for output in response.output if output.type == "image_generation_call"]

    if image_data:
        image_base64 = image_data[0]
        with open(f"{filename}.png", "wb") as f:
            f.write(base64.b64decode(image_base64))

    return True

if __name__ == '__main__':
    filename = str(input('Qual o nome do arquivo de saída? (Ex: cachorro_voando): '))
    description = str(input('Descrição da imagem a ser gerada: '))
    
    was_generated = image_generator(filename=filename, description=description)

    if was_generated:
        print(f'A imagem foi gerada e salva no arquivo {filename}.png')
    else:
        print('Algo deu errado.')
