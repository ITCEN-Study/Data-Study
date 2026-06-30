from bs4 import BeautifulSoup

def test_scraping():
    with open("exercise_bs_decoded.txt", "r", encoding="utf-8") as f:
        html = f.read()
    
    bs = BeautifulSoup(html, "html.parser")
    
    with open("exercise_bs_extracted.txt", "w", encoding="utf-8") as out:
        out.write("1. h1 태그의 콘텐츠:\n")
        out.write(bs.find("h1").text + "\n\n")
        
        out.write("2. 텍스트 형식으로 내용을 가지고 있는 <a> 태그의 콘텐츠와 href 속성값:\n")
        for a in bs.find_all("a"):
            if not a.find("img"):
                out.write(f"{a.text.strip()} : {a.get('href')}\n")
        out.write("\n")
        
        out.write("3. img 태그의 src 속성값:\n")
        out.write(bs.find("img").get("src") + "\n\n")
        
        out.write("4. 첫 번째 h2 태그의 콘텐츠:\n")
        out.write(bs.find("h2").text + "\n\n")
        
        out.write("5. <ul> 태그의 자식 태그들 중 style 속성의 값이 green으로 끝나는 태그의 콘텐츠:\n")
        ul = bs.find("ul")
        for li in ul.find_all("li"):
            style = li.get("style", "")
            if style.endswith("green"):
                out.write(li.text + "\n")
        out.write("\n")
        
        out.write("6. 두 번째 h2 태그의 콘텐츠:\n")
        h2_tags = bs.find_all("h2")
        if len(h2_tags) > 1:
            out.write(h2_tags[1].text + "\n")
        out.write("\n")
        
        out.write("7. ol 태그의 모든 자식 태그들의 콘텐츠:\n")
        for li in bs.find("ol").find_all("li"):
            out.write(li.text + "\n")
        out.write("\n")
        
        out.write("8. table 태그의 모든 자손 태그들의 콘텐츠:\n")
        table = bs.find("table")
        # Let's write the text of each cell (th, td) or descendents
        # The prompt says "table 태그의 모든 자손 태그들의 콘텐츠"
        # Let's print out all th/td cell contents in order:
        cells = table.find_all(["th", "td"])
        out.write(", ".join(c.text for c in cells) + "\n\n")
        
        out.write("9. name이라는 클래스 속성을 갖는 tr 태그의 콘텐츠:\n")
        tr_name = bs.find("tr", class_="name")
        if tr_name:
            out.write(" ".join(th.text for th in tr_name.find_all("th")) + "\n")
        out.write("\n")
        
        out.write("10. target이라는 아이디 속성을 갖는 td 태그의 콘텐츠:\n")
        td_target = bs.find("td", id="target")
        if td_target:
            out.write(td_target.text + "\n")
        out.write("\n")

if __name__ == "__main__":
    test_scraping()
