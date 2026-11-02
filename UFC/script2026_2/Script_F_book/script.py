def fernanda_book_generator():
    with open("texts/Mensagens para Fernanda - LISAN.txt", "r", encoding="utf-8") as file:
        book = []
        chapter = {
            "author": "",
            "content": ""
        }

        for line in file.read().splitlines():
            if line.isspace():
                continue

            if chapter["author"] != "":

                if line.find("[NAME]"):
                    chapter["content"] += line.strip() + ' '
                else:
                    chapter["content"] = chapter["content"].strip()
                    book.append(chapter.copy())
                    chapter["author"] = ""
                    chapter["content"] = ""

            if "[NAME]" in line:
                chapter["author"] = line.replace("[NAME]", "").strip()

    chapter["content"] = chapter["content"].strip()
    book.append(chapter)

    with open("texts/fernanda_book.txt", "w", encoding="utf-8") as file:
        for chapter in book:
            file.write(f"Autor: {chapter["author"]}\n")
            file.write(f"{chapter["content"]}\n\n")

if __name__ == '__main__':
    fernanda_book_generator()