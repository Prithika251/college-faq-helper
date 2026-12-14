
def read_faq():
    file = open("data/faq.md", "r")

    for line in file:
        if line.startswith("## "):
            print(line.strip())

    file.close()


print("College FAQ Headings")
print("--------------------")

read_faq()
