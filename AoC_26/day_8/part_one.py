if __name__ == "__main__":
    with open("input.txt", "r") as f:
        input_txt = f.read()
    parts = input_txt.split('\n')
    seed = parts[0].split(":")[1].strip()
    pwd_start = int(parts[1].split(":")[1].strip())
    pwd_len = int(parts[2].split(":")[1].strip())
    step = 1
    string = seed
    while(len(string) <= pwd_start+pwd_len):
        str_to_add = string[step-1:step+step-1]
        str_to_add = str_to_add[::-1]
        string += str_to_add
        step += 1
    print(string[pwd_start-1:pwd_start-1+pwd_len])
