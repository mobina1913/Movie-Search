genres=["Action","Comedy","Crime","Drama","Family","Horror","Romance","Sci-Fi","Animation"]
countries=["USA","France","Iran","Japan","South Korea","China"]

class Movie:
    def __init__(self,title,genre,country,year,rating,summary):
        self.title=title
        self.genre=genre
        self.country=country
        self.year=int(year)
        self.rating=float(rating)
        self.summary=summary

    def show_info(self):
        print(self.title,"|",self.genre,"|",self.country,"|",self.year,"|",self.rating,"|",self.summary)

def load_movies():
    movies=[]
    try:
        file=open("movies.txt","rt")
        for line in file:
            data=line.strip().split(",")
            if len(data)==6:
                m=Movie(data[0],data[1],data[2],data[3],data[4],data[5])
                movies.append(m)
        file.close()
        return movies
    except:
        print("such file not found")

def show_all(movies):
    i=1
    for m in movies:
        print(i,end=".")
        m.show_info()
        i+=1
    
def categories(movies):
    print("Genres:")
    for i in range(len(genres)):
        print(i+1,genres[i])
    n=int(input("Choose genre:"))
    if n<1 or n>len(genres):
        return
    g=genres[n-1]
    print("Movies in",g,":")
    i=1
    for m in movies:
        if m.genre==g:
            print(i,end=".")
            m.show_info()
            i+=1

def top_movies(movies):
    print("Top movies:")
    i=1
    for m in movies:
        if m.rating>=8.5:
            print(i,end=".")
            m.show_info()
            i+=1
    
def advanced_search(movies):
    results=movies

    print("Genres:")
    print("0.Skip")
    for i in range(len(genres)):
        print(i+1,genres[i])
    g_choice=int(input("Choose genre:"))
    if g_choice!=0 and 1<=g_choice<=len(genres):
        new_list=[]
        for m in results:
            if m.genre==genres[g_choice-1]:
                new_list.append(m)
        results=new_list

    print("Countries:")
    print("0.Skip")
    for i in range(len(countries)):
        print(i+1,countries[i])
    c_choice=int(input("Choose country:"))
    if c_choice!=0 and 1<=c_choice<=len(countries):
        new_list=[]
        for m in results:
            if m.country==countries[c_choice-1]:
                new_list.append(m)
        results=new_list
        
    min_rate=input("Min rating(enter to skip):")
    if min_rate!="":
        new_list=[]
        for m in results:
            if m.rating>=float(min_rate):
                new_list.append(m)
        results=new_list

    max_rate=input("Max rating(enter to skip):")
    if max_rate!="":
        new_list=[]
        for m in results:
            if m.rating<=float(max_rate):
                new_list.append(m)
        results=new_list

    print("Year:")
    print("0.Skip")
    print("1.Single year")
    print("2.Year range")
    y_choice=int(input("Choose:"))

    if y_choice==1:
        y=int(input("Year:"))
        new_list=[]
        for m in results:
            if m.year==y:
                new_list.append(m)
        results=new_list

    elif y_choice==2:
        y1=int(input("From year:"))
        y2=int(input("To year:"))
        new_list=[]
        for m in results:
            if m.year>=y1 and m.year<=y2:
                new_list.append(m)
        results=new_list

    if len(results)==0:
        print("Nothing found")
        return

    i=1
    for m in results:
        print(i,end=".")
        m.show_info()
        i+=1

def add_movies(movies):
    title=input("title:")
    genre=input("genre:")
    country=input("country:")
    year=input("year:")
    rating=input("rating:")
    summary=input("summary:")
    m=Movie(title,genre,country,year,rating,summary)
    movies.append(m)
    file=open("movies.txt","a")
    file.write("\n")
    file.write(m.title+","+m.genre+","+m.country+","+str(m.year)+","+str(m.rating)+","+m.summary)
    file.close()
    print("movie added")
    
def main():
    movies=load_movies()
    while True:
        print("\n1.Show all movies")
        print("2.Categories")
        print("3.Top movies")
        print("4.Advanced search")
        print("5.add movies")
        print("6.Exit")
        ch=input("Choose: ")

        if ch=="1":
            print()
            show_all(movies)
        elif ch=="2":
            print()
            categories(movies)
        elif ch=="3":
            print()
            top_movies(movies)
        elif ch=="4":
            print()
            advanced_search(movies)
        elif ch=="5":
            print()
            add_movies(movies)
        elif ch=="6":
            break

main()