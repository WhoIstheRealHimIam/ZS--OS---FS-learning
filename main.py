from hf import gen_response

def run_activity():
    print("lets explore zero shot one shot and few shot learning")

    category = input("enter a category like animal food or city: ").strip()
    item = input(f"enter a specific {category}: ").strip()

    if not category or not item:
        print("please fill both fields")
        return
    
    zero_shot = f"is {item} a {category} just answer yes or no"
    print("\nzero shot learning")
    print(f"response: {gen_response(zero_shot , temperature=0.3, max_tokens=1024)}")

    one_shot = f"""here is one example

category fruit
item apple
answer yes apple is a fruit

now try this

category {category}
item {item}
answer:"""
    
    print("\none shot learning")
    print(f"response: {gen_response(one_shot, temperature=0.3, max_tokens=1024)}")


    few_shot = f"""here are some examples

category fruit
item apple
answer yes apple is a fruit

category animal
item dog
answer yes dog is an animal

category city
item paris
answer yes paris is a city

now try this

category {category}
item {item}
answer:"""

    print("\nfew shot learning")
    print(f"response: {gen_response(few_shot, temperature=0.3, max_tokens=1024)}")

    creative_prompt = f"""here is an example

word moon
story the moon winked at the lovers as they shared their first kiss

now write one

word {item}
story:"""

    print("\ncreative example")
    print(f"response: {gen_response(creative_prompt, temperature = 0.8 , max_tokens=1024)}")


    print("\nthink about this")
    print("how did the answers change between zero one and few shot")
    print("which one felt most useful")
    print("did the examples help guide the answer")

if __name__ == "__main__":
    run_activity()